#!/usr/bin/env python3
"""Ping IndexNow for new or changed tossmap.com pages (stdlib only).

Default mode diffs docs/ and the sitemap against a saved state commit (or
--since). It POSTs at most 10,000 new or changed https://tossmap.com URLs in
one batch, does nothing when none changed, and logs the HTTP status to
/workspace/tossmap/indexnow-log.md.

Never prints the IndexNow key or the key-file URL.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HOST = "tossmap.com"
BASE = f"https://{HOST}"
ENDPOINT = "https://api.indexnow.org/indexnow"
MAX_URLS = 10_000
ET_ZONE = ZoneInfo("America/New_York")

REPO_ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = Path("/workspace/tossmap/indexnow-state.json")
LOG_PATH = Path("/workspace/tossmap/indexnow-log.md")
EXTRA_CONTENT_URLS = {
    f"{BASE}/sitemap.xml",
    f"{BASE}/llms.txt",
    f"{BASE}/llms-full.txt",
}
KEY_CANDIDATES = [
    Path("/workspace/tossmap/indexnow-key.txt"),
    REPO_ROOT / "data" / "indexnow-key.txt",
]


def load_key(path: str | None = None) -> str:
    paths = [Path(path)] if path else KEY_CANDIDATES
    for p in paths:
        if p and p.is_file():
            key = p.read_text().strip()
            if re.fullmatch(r"[A-Fa-f0-9]{32}", key):
                return key
    raise SystemExit("IndexNow key file not found (expected data/indexnow-key.txt)")


def parse_sitemap_text(text: str) -> list[str]:
    root = ET.fromstring(text)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [u.text.strip() for u in root.findall("sm:url/sm:loc", ns) if u.text]
    if not urls:
        # Try without namespace in case a local copy dropped it
        urls = [u.text.strip() for u in root.findall("url/loc") if u and u.text]
    return urls


def sitemap_urls(path: Path) -> list[str]:
    urls = parse_sitemap_text(path.read_text())
    if not urls:
        raise SystemExit(f"No URLs found in {path}")
    return urls


def git_output(repo: Path, args: list[str], check: bool = True) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
    )
    if check and result.returncode != 0:
        err = (result.stderr or result.stdout or "").strip() or f"exit {result.returncode}"
        raise SystemExit(f"git {' '.join(args)} failed: {err}")
    return result.stdout


def git_ok(repo: Path, args: list[str]) -> bool:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0


def current_commit(repo: Path) -> str:
    return git_output(repo, ["rev-parse", "HEAD"]).strip()


def resolve_since(repo: Path, since: str | None, state_path: Path) -> str | None:
    if since:
        sha = git_output(repo, ["rev-parse", "--verify", since]).strip()
        return sha
    if state_path.is_file():
        try:
            data = json.loads(state_path.read_text())
        except json.JSONDecodeError as exc:
            raise SystemExit(f"Could not parse state file {state_path}: {exc}") from exc
        sha = (data.get("last_commit") or "").strip()
        if not sha:
            return None
        if not git_ok(repo, ["cat-file", "-e", f"{sha}^{{commit}}"]):
            raise SystemExit(
                f"State file {state_path} points at unknown commit {sha[:12]}. "
                "Pass --since COMMIT to reset."
            )
        return sha
    return None


def docs_path_to_url(path: str) -> str | None:
    rel = path[len("docs/") :] if path.startswith("docs/") else path
    if not rel or rel.endswith("/"):
        return None
    if rel == "index.html":
        return f"{BASE}/"
    if rel.endswith("/index.html"):
        return f"{BASE}/{rel[: -len('index.html')]}"
    return f"{BASE}/{rel}"


def changed_docs_paths(repo: Path, since: str) -> list[str]:
    # Working tree (and HEAD) versus the last pinged or --since commit.
    text = git_output(
        repo,
        ["diff", "--name-only", "--diff-filter=ACMR", since, "--", "docs/"],
    )
    return [line.strip() for line in text.splitlines() if line.strip()]


def sitemap_at_commit(repo: Path, commit: str, sitemap_rel: str) -> set[str]:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{commit}:{sitemap_rel}"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return set()
    return set(parse_sitemap_text(result.stdout))


def is_tossmap_url(url: str) -> bool:
    return url.startswith(f"{BASE}/") or url == BASE or url == f"{BASE}/"


def collect_changed_urls(repo: Path, since: str, sitemap_path: Path, current: list[str]) -> list[str]:
    sitemap_set = set(current)
    allowed = sitemap_set | EXTRA_CONTENT_URLS
    found: list[str] = []
    seen: set[str] = set()

    def add(url: str) -> None:
        if url in seen or not is_tossmap_url(url) or url not in allowed:
            return
        seen.add(url)
        found.append(url)

    for path in changed_docs_paths(repo, since):
        url = docs_path_to_url(path)
        if url:
            add(url)

    old = sitemap_at_commit(repo, since, os.path.relpath(sitemap_path, repo))
    for url in current:
        if url not in old:
            add(url)

    return found


def now_et_label() -> str:
    now = datetime.now(ET_ZONE)
    # e.g. 2026-12-07 10:04 AM ET
    return now.strftime("%Y-%m-%d %-I:%M %p ET")


def append_log(log_path: Path, lines: list[str]) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    block = "\n".join(lines).rstrip() + "\n\n"
    existing = log_path.read_text() if log_path.is_file() else ""
    if not existing:
        existing = "# TossMap IndexNow log\n\n"
    log_path.write_text(existing + block)


def save_state(state_path: Path, commit: str, urls: list[str], status: int | None) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "last_commit": commit,
        "last_pinged_at": datetime.now(ET_ZONE).isoformat(),
        "last_http_status": status,
        "url_count": len(urls),
    }
    state_path.write_text(json.dumps(payload, indent=2) + "\n")


def check_key_live(key: str, timeout: int = 20) -> int:
    url = f"{BASE}/{key}.txt"
    req = urllib.request.Request(
        url,
        method="GET",
        headers={"User-Agent": "TossMap-IndexNow-Check/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", "replace").strip()
            if body != key:
                raise SystemExit(
                    f"IndexNow key file HTTP {resp.status}, but the body did not match the key file."
                )
            return resp.status
    except urllib.error.HTTPError as exc:
        return exc.code


def post_indexnow(key: str, urls: list[str], timeout: int = 60) -> tuple[int, str]:
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"{BASE}/{key}.txt",
        "urlList": urls,
    }
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            extra = resp.read().decode("utf-8", "replace")
            return resp.status, extra
    except urllib.error.HTTPError as exc:
        extra = exc.read().decode("utf-8", "replace")
        return exc.code, extra


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Ping IndexNow for new or changed TossMap pages")
    ap.add_argument("--all", action="store_true", help="Ping every URL in the sitemap")
    ap.add_argument("--changed", nargs="+", metavar="URL", help="Ping these URLs only")
    ap.add_argument(
        "--since",
        metavar="COMMIT",
        help="Diff docs/ and the sitemap against this commit (overrides the state file)",
    )
    ap.add_argument("--sitemap", default=str(REPO_ROOT / "docs" / "sitemap.xml"))
    ap.add_argument("--key-file")
    ap.add_argument("--state", default=str(STATE_PATH))
    ap.add_argument("--log", default=str(LOG_PATH))
    ap.add_argument("--repo", default=str(REPO_ROOT))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--check-key",
        action="store_true",
        help="Only confirm the live key file returns HTTP 200; print no key",
    )
    ap.add_argument(
        "--skip-key-check",
        action="store_true",
        help="Do not confirm the live key file before POSTing",
    )
    args = ap.parse_args(argv)

    repo = Path(args.repo).resolve()
    sitemap_path = Path(args.sitemap)
    if not sitemap_path.is_absolute():
        sitemap_path = (Path.cwd() / sitemap_path).resolve()
    state_path = Path(args.state)
    log_path = Path(args.log)

    key = load_key(args.key_file)

    if args.check_key:
        status = check_key_live(key)
        print(f"IndexNow key file HTTP {status}")
        return 0 if status == 200 else 1

    if args.changed:
        urls = []
        seen: set[str] = set()
        for url in args.changed:
            if url in seen or not is_tossmap_url(url):
                continue
            seen.add(url)
            urls.append(url)
        if not urls:
            raise SystemExit("No tossmap.com URLs were given to --changed")
        since_used = None
        mode = "changed"
    elif args.all:
        urls = [u for u in sitemap_urls(sitemap_path) if is_tossmap_url(u)]
        if not urls:
            raise SystemExit("No tossmap.com URLs found in the sitemap")
        since_used = None
        mode = "all"
    else:
        since_used = resolve_since(repo, args.since, state_path)
        if not since_used:
            raise SystemExit(
                "No IndexNow state file yet. Pass --since COMMIT for the first ping "
                "(the commit before the pages you want to submit)."
            )
        current = [u for u in sitemap_urls(sitemap_path) if is_tossmap_url(u)]
        urls = collect_changed_urls(repo, since_used, sitemap_path, current)
        mode = "diff"

    if not urls:
        print("No new or changed tossmap.com URLs; no IndexNow ping sent.")
        if not args.dry_run:
            append_log(
                log_path,
                [
                    f"## {now_et_label()}",
                    f"- Mode: {mode}",
                    f"- Commit: {current_commit(repo)}",
                    f"- Compared to: {since_used}" if since_used else "- Compared to: n/a",
                    "- URLs: 0",
                    "- HTTP: skipped (no new or changed pages)",
                ],
            )
        return 0

    if len(urls) > MAX_URLS:
        raise SystemExit(
            f"Refusing to ping {len(urls)} URLs; IndexNow allows at most {MAX_URLS} per batch."
        )

    commit = current_commit(repo)
    print(f"IndexNow: {len(urls)} new or changed URL(s) ({mode})")

    if args.dry_run:
        print("Dry run; no POST sent. Key file is not printed.")
        for url in urls:
            print(url)
        return 0

    if not args.skip_key_check:
        key_status = check_key_live(key)
        if key_status != 200:
            append_log(
                log_path,
                [
                    f"## {now_et_label()}",
                    f"- Mode: {mode}",
                    f"- Commit: {commit}",
                    f"- Compared to: {since_used}" if since_used else "- Compared to: n/a",
                    f"- URLs: {len(urls)}",
                    f"- HTTP: skipped (key file HTTP {key_status})",
                ],
            )
            print(f"IndexNow key file HTTP {key_status}; no ping sent.")
            return 1
        print(f"IndexNow key file HTTP {key_status}")

    try:
        status, extra = post_indexnow(key, urls)
    except urllib.error.URLError as exc:
        append_log(
            log_path,
            [
                f"## {now_et_label()}",
                f"- Mode: {mode}",
                f"- Commit: {commit}",
                f"- Compared to: {since_used}" if since_used else "- Compared to: n/a",
                f"- URLs: {len(urls)}",
                f"- HTTP: request failed ({exc})",
            ],
        )
        print(f"IndexNow request failed: {exc}")
        return 1

    ok = status in (200, 202)
    log_lines = [
        f"## {now_et_label()}",
        f"- Mode: {mode}",
        f"- Commit: {commit}",
        f"- Compared to: {since_used}" if since_used else "- Compared to: n/a",
        f"- URLs: {len(urls)}",
        f"- HTTP: {status}",
        "- URL list:",
        *[f"  - {u}" for u in urls],
    ]
    if extra.strip():
        # Response bodies should not contain the key; keep a short excerpt only.
        excerpt = extra.strip().replace("\n", " ")[:300]
        log_lines.append(f"- Response: {excerpt}")
    append_log(log_path, log_lines)

    print(f"IndexNow HTTP {status} ({len(urls)} URLs)")
    if extra.strip():
        # Do not print raw bodies that might echo the key back.
        print("IndexNow returned a response body (see the log; the key is not printed).")

    if ok:
        save_state(state_path, commit, urls, status)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
