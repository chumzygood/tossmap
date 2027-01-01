"""Offline regression checks; run after seed_data.py and build.py (stdlib only)."""
import datetime
import json
import re
import unittest
import xml.etree.ElementTree as ET
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from facility_questions import QUESTIONS, UNKNOWN

BASE='https://tossmap.com'
D=json.loads(Path('data/facilities.json').read_text())
slug=lambda s: re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def city_path(m): return f'/{slug(m["st"])}/{slug(m["city"])}/'
def facility_path(m,f): return city_path(m)+f['slug']+'/'
def norm(s): return ' '.join(s.split())
class Doc(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.links=[]; self.jsonld=[]; self.visible=[]; self.script=None; self.buf=[]
        self.canonical=[]; self.h1=0; self.rows=0; self.ids=[]
        self.feed(text); self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='script': self.script=a.get('type','other'); self.buf=[]
        if tag=='a' and 'href' in a: self.links.append(a['href'])
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a['href'])
        if tag=='h1': self.h1+=1
        if tag=='tr': self.rows+=1
        if 'id' in a: self.ids.append(a['id'])
    def handle_endtag(self,tag):
        if tag=='script':
            if self.script=='application/ld+json': self.jsonld.append(json.loads(''.join(self.buf)))
            self.script=None
    def handle_data(self,data):
        if self.script is not None: self.buf.append(data)
        else: self.visible.append(data)

def read(path): return Doc(Path('docs'+path+'index.html').read_text())
def expected_checked_label(fs):
    ds=sorted({f['checked'] for f in fs}); a=datetime.date.fromisoformat(ds[0]); b=datetime.date.fromisoformat(ds[-1])
    if (a.year,a.month)==(b.year,b.month): return f"Checked {a.strftime('%b %Y')}"
    if a.year==b.year: return f"Checked {a.strftime('%b %-d')}–{b.strftime('%b %-d, %Y')}"
    return f"Checked {a.strftime('%b %-d, %Y')}–{b.strftime('%b %-d, %Y')}"
class FacilityTests(unittest.TestCase):
    def test_seed_and_stable_unique_paths(self):
        paths=[]
        for m in D:
            for f in m['facilities']:
                paths.append(facility_path(m,f))
                self.assertEqual(set(f['questions']),{k for k,_ in QUESTIONS})
                self.assertRegex(f['slug'],r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
                for k,a in f['questions'].items():
                    self.assertIn(a['answer'],('yes','no',UNKNOWN))
                    if a['answer']!=UNKNOWN: self.assertTrue(a['evidence'],(f['name'],k))
        self.assertEqual(len(paths),343)
        self.assertEqual(len(set(paths)),len(paths))
    def test_all_facility_pages_and_visible_schema(self):
        sitemap={u.text for u in ET.parse('docs/sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        queue=Path('data/facility-indexing-queue.txt').read_text().splitlines()
        llms=Path('docs/llms.txt').read_text()
        for m in D:
            city=read(city_path(m))
            for f in m['facilities']:
                p=facility_path(m,f); doc=read(p); text=norm(' '.join(doc.visible))
                self.assertEqual(doc.canonical,[BASE+p]); self.assertEqual(doc.h1,1)
                self.assertEqual(doc.rows,13); self.assertIn(p,city.links)
                self.assertIn(city_path(m),doc.links); self.assertIn(f['source'],doc.links)
                self.assertIn(f['address'],text); self.assertIn(f['operator'],text)
                self.assertIn(BASE+p,sitemap); self.assertIn(BASE+p,queue); self.assertIn(BASE+p,llms)
                self.assertEqual(len(doc.ids),len(set(doc.ids)))
                graph=doc.jsonld[0]['@graph']; place=next(x for x in graph if x['@type']=='Place')
                self.assertEqual(place['@id'],BASE+city_path(m)+'#'+slug(f['name']))
                self.assertEqual(place['url'],BASE+p)
                self.assertEqual(place['address']['@type'],'PostalAddress')
                faq=next(x for x in graph if x['@type']=='FAQPage')
                self.assertEqual(len(faq['mainEntity']),12)
                for qa in faq['mainEntity']:
                    self.assertIn(norm(qa['name']),text)
                    self.assertIn(norm(qa['acceptedAnswer']['text']),text)
                for other in m['facilities']:
                    if other is not f: self.assertIn(facility_path(m,other),doc.links)
                for ms,key in [('paint','paint'),('tires','tires'),('e-waste','e_waste'),('batteries','batteries'),('motor-oil','motor_oil'),('household-chemicals','household_chemicals')]:
                    if f['questions'][key]['answer']=='yes':
                        anchor=f'/{ms}/#{slug(m["city"])}-{slug(m["st"])}'
                        self.assertIn(anchor,doc.links); self.assertIn(anchor.split('#')[1],read(f'/{ms}/').ids)
        self.assertEqual(len(queue),343); self.assertEqual(len(set(queue)),343)
        self.assertTrue(queue[0].startswith(BASE+'/va/richmond/'))
        self.assertEqual(len(sitemap),442)
    def test_state_pages_itemlist_matches_city_links(self):
        states={}
        for m in D: states.setdefault(m['st'],[]).append(m)
        for st,ms in states.items():
            doc=read(f'/{slug(st)}/'); graph=doc.jsonld[0]['@graph']
            il=next(x for x in graph if x['@type']=='ItemList')
            self.assertEqual(il['numberOfItems'],len(ms))
            self.assertEqual([x['url'] for x in il['itemListElement']],[BASE+city_path(m) for m in ms])
            for m in ms:
                self.assertIn(city_path(m),doc.links)
                for f in m['facilities']:
                    self.assertIn(facility_path(m,f),doc.links)
            self.assertTrue(any(x['@type']=='CollectionPage' for x in graph))
    def test_city_pages_itemlist_matches_facility_cards(self):
        for m in D:
            if not m['facilities']: continue
            doc=read(city_path(m)); graph=doc.jsonld[0]['@graph']
            cp=next(x for x in graph if x['@type']=='CollectionPage')
            il=next(x for x in graph if x['@type']=='ItemList')
            self.assertEqual(cp['mainEntity']['@id'],il['@id'])
            self.assertEqual(il['numberOfItems'],len(m['facilities']))
            self.assertEqual([x['url'] for x in il['itemListElement']],[BASE+facility_path(m,f) for f in m['facilities']])
            for f in m['facilities']: self.assertIn(facility_path(m,f),doc.links)
    def test_city_and_state_pages_are_answer_ready(self):
        ns='{http://www.sitemaps.org/schemas/sitemap/0.9}'
        lastmod={}
        for url in ET.parse('docs/sitemap.xml').getroot():
            loc=url.find(f'{ns}loc'); lm=url.find(f'{ns}lastmod')
            if loc is not None and lm is not None:
                lastmod[loc.text]=lm.text
        for m in D:
            if not m['facilities']: continue
            doc=read(city_path(m)); text=norm(' '.join(doc.visible))
            chk=max(f['checked'] for f in m['facilities'])
            updated=f"Updated {datetime.date.fromisoformat(chk).strftime('%B %-d, %Y')}."
            self.assertIn(updated, text)
            self.assertIn(expected_checked_label(m['facilities']), text, city_path(m))
            graph=doc.jsonld[0]['@graph']
            cp=next(x for x in graph if x['@type']=='CollectionPage')
            self.assertEqual(cp.get('dateModified'), chk, city_path(m))
            self.assertEqual(lastmod[BASE+city_path(m)], chk)
            faq=next(x for x in graph if x['@type']=='FAQPage')
            hours_q=next((qa for qa in faq['mainEntity'] if qa['name']==f"What hours, fees and accepted items are listed in {m['city']}?"), None)
            self.assertIsNotNone(hours_q, city_path(m))
            ans=hours_q['acceptedAnswer']['text']
            self.assertIn(norm(ans), text)
            for f in m['facilities']:
                self.assertIn(f['name'], ans)
                self.assertIn(f['hours'], ans)
                self.assertIn(f['accepts'], ans)
                if (f.get('fees') or '').strip():
                    self.assertIn(f['fees'], ans)
                else:
                    self.assertIn(f"{f['name']}: hours {f['hours']}; fees check source;", ans)
                fdoc=read(facility_path(m,f)); ftext=norm(' '.join(fdoc.visible))
                wp=next(x for x in fdoc.jsonld[0]['@graph'] if x['@type']=='WebPage')
                self.assertEqual(wp['dateModified'], f['checked'])
                self.assertEqual(lastmod[BASE+facility_path(m,f)], f['checked'])
                self.assertIn(f"Updated {datetime.date.fromisoformat(f['checked']).strftime('%B %-d, %Y')}.", ftext)
                self.assertIn(f"Last checked {f['checked']}.", ftext)
                # Existing Place / Event schema stays in place.
                self.assertTrue(any(x['@type']=='Place' for x in fdoc.jsonld[0]['@graph']))
        states={}
        for m in D: states.setdefault(m['st'],[]).append(m)
        for st,ms in states.items():
            doc=read(f'/{slug(st)}/')
            chk=max(f['checked'] for m in ms for f in m['facilities'])
            cp=next(x for x in doc.jsonld[0]['@graph'] if x['@type']=='CollectionPage')
            self.assertEqual(cp.get('dateModified'), chk, st)
            self.assertEqual(lastmod[BASE+f'/{slug(st)}/'], chk)
            self.assertIn(expected_checked_label([f for m in ms for f in m['facilities']]), norm(' '.join(doc.visible)), st)
        self.assertIn('API for agents: https://api.tossmap.com/llms.txt', Path('docs/llms.txt').read_text())
    def test_material_links_match_explicit_answers(self):
        for path,key in [('paint','paint'),('tires','tires'),('e-waste','e_waste'),('batteries','batteries'),('motor-oil','motor_oil'),('household-chemicals','household_chemicals')]:
            mat=read('/'+path+'/')
            for m in D:
                for f in m['facilities']:
                    p=facility_path(m,f)
                    if f['questions'][key]['answer']=='yes':
                        self.assertIn(p,mat.links); self.assertIn('/'+path+'/',read(p).links)
                    else: self.assertNotIn(p,mat.links)
    def test_every_html_internal_link_and_jsonld(self):
        for path in Path('docs').rglob('*.html'):
            doc=Doc(path.read_text())
            for href in doc.links:
                u=urlsplit(href)
                if u.scheme or u.netloc: continue
                if not u.path.startswith('/'): continue
                target=Path('docs'+unquote(u.path))
                if u.path.endswith('/'): target=target/'index.html'
                self.assertTrue(target.exists(),f'{path}: broken link {href}')
    def test_material_hub_seo_uses_live_counts(self):
        def count(key):
            n=sum(1 for m in D for f in m['facilities'] if f['questions'][key]['answer']=='yes')
            metros=sum(1 for m in D if any(f['questions'][key]['answer']=='yes' for f in m['facilities']))
            return n,metros
        tn,tm=count('tires'); hn,hm=count('household_chemicals')
        tires=Path('docs/tires/index.html').read_text()
        hhw=Path('docs/household-chemicals/index.html').read_text()
        home=Path('docs/index.html').read_text()
        self.assertIn(f'<title>Tire disposal near me: {tn} official drop-off sites | TossMap</title>',tires)
        self.assertIn('<h1>Tire disposal near you: official drop-off sites by city</h1>',tires)
        self.assertIn(f'content="Tire disposal near you: {tn} official drop-off sites in {tm} US metros, with addresses, hours, tire limits, fees and a source link for every listing."',tires)
        self.assertIn('<h2>Where is tire disposal near me?</h2>',tires)
        self.assertIn(f'TossMap lists {tn} official drop-off sites in {tm} US metro areas that list tires as accepted.',tires)
        self.assertIn(f'<title>Household hazardous waste disposal near me: {hn} sites | TossMap</title>',hhw)
        self.assertIn('<h1>Household hazardous waste disposal near you</h1>',hhw)
        self.assertIn(f'content="Household hazardous waste (HHW) disposal near you: {hn} official drop-off sites in {hm} US metros, with hours, limits and source links."',hhw)
        self.assertIn('metros: addresses, hours, fees and sources, checked regularly.',home)
        # Nov 29 2026: every indexable page title stays within 70 characters.
        import glob,html as _h,re as _re
        for p in glob.glob('docs/**/*.html',recursive=True):
            if '/embed/' in p: continue
            t=_re.search(r'<title>(.*?)</title>',Path(p).read_text(),_re.S)
            if t: self.assertLessEqual(len(_h.unescape(t.group(1))),70,p)
        self.assertNotIn('metros—addresses',home)
    def test_home_links_upcoming_and_recent_listings(self):
        import datetime
        home=read('/'); text=norm(''.join(home.visible)); today=datetime.date.today().isoformat()
        latest=max(f['checked'] for m in D for f in m['facilities'])
        for m in D:
            for f in m['facilities']:
                mm=re.search(r'(?:Event:\s*|Collection days:\s*|next:\s*)(?:(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2})(?:[–-]\d{1,2})?,\s*(20\d{2})',f['hours'])
                if mm:
                    d=datetime.date(int(mm.group(3)),['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'].index(mm.group(1))+1,int(mm.group(2))).isoformat()
                    if d>=today: self.assertIn(facility_path(m,f),home.links,f['name'])
        self.assertIn('Upcoming collection days',text); self.assertIn('Recently added or re-checked',text)
        self.assertTrue(any(facility_path(m,f) in home.links for m in D for f in m['facilities'] if f['checked']==latest))
    def test_past_one_day_events_have_no_event_schema_and_say_so(self):
        import datetime
        today=datetime.date.today().isoformat(); months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        for m in D:
            for f in m['facilities']:
                mm=re.search(r'Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2}),\s*(20\d{2})',f['hours'])
                if not mm: continue
                d=datetime.date(int(mm.group(3)),months.index(mm.group(1))+1,int(mm.group(2))).isoformat()
                html_text=Path('docs'+facility_path(m,f)+'index.html').read_text()
                if d<today:
                    self.assertNotIn('"@type": "Event"',html_text,f['name']); self.assertIn('Past event:',html_text,f['name'])
                else:
                    self.assertIn('"@type": "Event"',html_text,f['name']); self.assertNotIn('Past event:',html_text,f['name'])
    def test_suggest_fix_mailto_includes_page_path(self):
        from urllib.parse import quote
        samples=['/','/oh/','/oh/cleveland/']
        m=next(x for x in D if x['city']=='Cleveland')
        fac=facility_path(m,m['facilities'][0])
        samples.append(fac)
        for path in samples:
            href='mailto:toolshed@mail.grokbot.com?subject='+quote(f'TossMap fix: {path}', safe='')
            doc=read(path)
            self.assertIn(href, doc.links, path)
            html=Path('docs'+path+'index.html').read_text()
            self.assertIn('Suggest a fix or leave a review', html)
        html=Path('docs'+fac+'index.html').read_text()
        self.assertIn('Is this info wrong? Suggest a fix', html)
        self.assertGreaterEqual(read(fac).links.count('mailto:toolshed@mail.grokbot.com?subject='+quote(f'TossMap fix: {fac}', safe='')), 2)
    def test_robots_allows_ai_crawlers_and_keeps_sitemap(self):
        text=Path('docs/robots.txt').read_text()
        self.assertIn('User-agent: *\nAllow: /', text)
        for bot in ('GPTBot','ChatGPT-User','OAI-SearchBot','ClaudeBot','Claude-SearchBot','Claude-User','PerplexityBot','Google-Extended'):
            self.assertIn(f'User-agent: {bot}\nAllow: /', text)
        self.assertIn('Sitemap: https://tossmap.com/sitemap.xml', text)

    def test_llms_intro_and_full_listings(self):
        llms=Path('docs/llms.txt').read_text()
        full=Path('docs/llms-full.txt').read_text()
        n=sum(len(m['facilities']) for m in D)
        self.assertIn(f'{n} drop-off sites', llms)
        self.assertIn(f'across {len(D)} US metro areas', llms)
        self.assertIn('https://tossmap.com/llms-full.txt', llms)
        self.assertRegex(llms.split('##',1)[0], r'verified against an official government or facility-operator source')
        self.assertIn('last-checked date', llms.split('##',1)[0])
        for m in D:
            for f in m['facilities']:
                self.assertIn(f['name'], full)
                self.assertIn(f['source'], full)
                self.assertIn(BASE+facility_path(m,f), full)
                self.assertIn(f"Last checked: {f['checked']}", full)

    def test_indexnow_key_file_is_published(self):
        key=Path('data/indexnow-key.txt').read_text().strip()
        self.assertRegex(key, r'^[A-Fa-f0-9]{32}$')
        self.assertEqual(Path('docs/'+key+'.txt').read_text().strip(), key)

    def test_direct_answer_lines_use_verified_fields(self):
        for m in D:
            city=Path('docs'+city_path(m)+'index.html').read_text()
            self.assertIn('<p class="lead">', city, city_path(m))
            if m['facilities']:
                self.assertIn(m['facilities'][0]['name'], city)
                self.assertIn(m['facilities'][0]['source'], city)
            for f in m['facilities']:
                p=facility_path(m,f)
                html=Path('docs'+p+'index.html').read_text()
                self.assertIn('<p class="lead">', html, p)
                self.assertIn(f['name'], html)
                self.assertIn(f['source'], html)
                # Lead sits immediately after H1 and uses only known fields.
                lead=re.search(r'<h1>.*?</h1><p class="lead">(.*?)</p>', html, re.S).group(1)
                visible=unescape(re.sub(r'<[^>]+>','',lead))
                hours=(f.get('hours') or '').strip().rstrip(' .')
                hours_short=bool(hours) and len(hours)<=70 and not re.search(r'\.', re.sub(r'(?i)\b[ap]\.m\.','',hours))
                if hours_short and hours in visible:
                    pass  # short hours may still be dropped to meet the word cap
                elif hours:
                    self.assertIn('See hours below', visible, p)
                    self.assertNotIn(hours, visible, p)
                else:
                    self.assertNotIn('hours not listed', visible.lower())
                    self.assertNotIn('See hours below', visible, p)
                fees=(f.get('fees') or '').strip()
                if not fees:
                    self.assertNotRegex(visible, r', not listed\.?$', p)
                    self.assertNotIn(', Free.', visible, p)
                else:
                    fee_text=fees.rstrip(' .')
                    simple=re.match(r'(?i)^free(\s+(?:for|with)\s+.{1,40})$', fee_text)
                    short_free=bool(re.fullmatch(r'free', fee_text, re.I))
                    short_for=bool(simple and not re.search(r'[;.$]', fee_text) and len(fee_text)<=60)
                    tmp=re.sub(r'(?i)\b[ap]\.m\.','',fee_text)
                    short_other=len(fee_text)<=60 and not re.search(r'[;.]', tmp) and not short_free and not short_for
                    if short_free:
                        if "and it's free" not in visible:
                            # Omitted only to keep the line within the word cap.
                            self.assertLessEqual(len(visible.split()), 35, p)
                        else:
                            self.assertNotIn(', Free', visible, p)
                    elif short_for:
                        if "and it's free"+simple.group(1) not in visible:
                            self.assertLessEqual(len(visible.split()), 35, p)
                        else:
                            self.assertNotIn(', Free', visible, p)
                    elif short_other:
                        if fee_text not in visible:
                            self.assertLessEqual(len(visible.split()), 35, p)
                    else:
                        self.assertNotIn(fee_text, visible, p)
                    self.assertNotRegex(visible, r', Free\.', p)
                self.assertLessEqual(len(visible.split()), 35, (p, len(visible.split()), visible))
                self.assertNotIn('None', visible)
                self.assertNotIn(UNKNOWN, visible)
                self.assertNotIn('[', visible, p)
                self.assertNotIn('[', lead, p)
                a=re.search(r'Source: <a href="([^"]+)"[^>]*>([^<]+)</a>', lead)
                self.assertIsNotNone(a, p)
                self.assertEqual(unescape(a.group(1)), f['source'], p)
                host=urlsplit(f['source']).netloc.lower()
                if host.startswith('www.'):
                    host=host[4:]
                self.assertEqual(unescape(a.group(2)), host, p)
                # Do not place a site in the metro core city when the address is elsewhere.
                loc=re.search(r',\s*([^,]+),\s*([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?\s*$', (f.get('address') or '').strip())
                if loc:
                    city_from_addr=loc.group(1).strip()
                    if city_from_addr.lower()!=m['city'].lower() and m['city'].lower() not in city_from_addr.lower():
                        self.assertNotIn(f"in {m['city']}, {m['st']}", visible, p)

    def test_known_rejection_and_conditional_cases(self):
        facilities={f['name']:f for m in D for f in m['facilities']}
        self.assertEqual(facilities['Keʻehi Transfer Station']['questions']['tires']['answer'],'no')
        self.assertEqual(facilities['Cuyahoga County Solid Waste District HQ (electronics drop-off bins)']['questions']['batteries']['answer'],'no')
        self.assertEqual(facilities['Residential Drop-Off Center – North']['questions']['e_waste']['answer'],UNKNOWN)
        self.assertEqual(facilities['Metro Central Hazardous Waste']['questions']['businesses_accepted']['answer'],'yes')
        self.assertIn('fire damage',facilities['North Wake HHW Facility']['source_notice'])
        self.assertEqual(facilities['ERG Environmental Services (Wayne County HHW)']['questions']['appointment_required']['answer'],'yes')
        self.assertEqual(facilities['New Kent County Main Refuse Site (Route 618)']['questions']['tires']['answer'],'no')
        self.assertEqual(facilities['Sheldon Road HHW Collection Center']['questions']['e_waste']['answer'],'no')
        self.assertEqual(facilities['Prince George County Convenience Center']['questions']['paint']['answer'],'no')


    def test_data_page_sample_and_access(self):
        n=sum(len(m['facilities']) for m in D)
        nmetros=len(D)
        nstates=len({m['st'] for m in D})
        sitemap={u.text for u in ET.parse('docs/sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        self.assertIn(BASE+'/data/', sitemap)
        doc=read('/data/')
        self.assertEqual(doc.canonical,[BASE+'/data/'])
        self.assertEqual(doc.h1,1)
        html=Path('docs/data/index.html').read_text()
        text=norm(' '.join(doc.visible))
        self.assertIn('/data/', read('/').links)
        self.assertIn('/data/', read(city_path(D[0])).links)
        self.assertIn('TossMap data: verified US drop-off listings', text)
        self.assertIn(f'{n} drop-off facilities', text)
        self.assertIn(f'{nmetros} US metro areas', text)
        self.assertIn(f'{nstates} states', text)
        self.assertIn('/data/sample.json', doc.links)
        self.assertIn('/data/sample.csv', doc.links)
        self.assertIn('https://api.tossmap.com/llms.txt', doc.links)
        self.assertIn('https://api.tossmap.com/mcp', text)
        self.assertIn('https://api.tossmap.com/.well-known/x402', doc.links)
        access=("Data access for AI agents: TossMap's verified drop-off data is available through a pay-per-call API at "
                "https://api.tossmap.com (x402, USDC on Base). Coverage checks are free and the first 3 searches per day "
                "are free. After that, searches cost $0.01, facility records $0.005, and the full dataset snapshot $2. "
                "A one-city snapshot costs $0.25 at GET https://api.tossmap.com/v1/snapshot/{metro} and returns every listing for one metro. "
                "Metro slugs are listed at https://api.tossmap.com/v1/coverage. "
                "MCP server: https://api.tossmap.com/mcp. Details: https://api.tossmap.com/llms.txt.")
        para=re.search(r'<h2>Data access for AI agents</h2><p>(.*?)</p>', html, re.S)
        self.assertIsNotNone(para)
        plain=re.sub(r'<[^>]+>','',unescape(para.group(1)))
        self.assertEqual(plain, access)
        # Prices stay in that access section: they must not appear in earlier visible copy.
        before=text.split('Data access for AI agents:')[0]
        self.assertNotIn('$0.01', before)
        self.assertNotIn('$0.005', before)
        self.assertNotIn('$2', before)
        self.assertNotIn('$0.25', before)
        self.assertNotIn('$5', before)

        self.assertIn('Confirm with the operator before driving; a listing does not guarantee acceptance.', text)
        self.assertIn('/data/license/', doc.links)
        self.assertIn('TossMap Data License v1.0', text)
        # Never publish the payment wallet.
        self.assertNotIn('0x80B72C', html)
        self.assertNotIn('0x80b72c', html.lower())
        sample=json.loads(Path('docs/data/sample.json').read_text())
        self.assertEqual(len(sample['listings']),10)
        self.assertIn('disclaimer', sample)
        self.assertEqual(sample['license'],'CC BY 4.0')
        self.assertEqual(sample['license_url'],BASE+'/data/license/')
        self.assertEqual(sample['attribution'],'TossMap (tossmap.com)')
        csv_text=Path('docs/data/sample.csv').read_text()
        self.assertIn('https://tossmap.com/data/license/', csv_text.splitlines()[0])
        self.assertIn('CC BY 4.0', csv_text.splitlines()[0])
        data_rows=[ln for ln in csv_text.splitlines() if ln and not ln.startswith('#')]
        self.assertEqual(len(data_rows),11)
        graph=doc.jsonld[0]['@graph']
        dataset=next(x for x in graph if x['@type']=='Dataset')
        offers=dataset['offers']
        self.assertIsInstance(offers, list)
        by_name={o['name']: o for o in offers}
        full=by_name['Full dataset snapshot']
        self.assertEqual(full['price'],'2.00')
        self.assertEqual(full['priceCurrency'],'USD')
        self.assertEqual(full['url'],'https://api.tossmap.com/v1/snapshot')
        metro=by_name['One-city snapshot']
        self.assertEqual(metro['price'],'0.25')
        self.assertEqual(metro['priceCurrency'],'USD')
        self.assertEqual(metro['url'],'https://api.tossmap.com/v1/snapshot/{metro}')
        self.assertEqual(dataset['license'],BASE+'/data/license/')
        self.assertTrue(any(d.get('contentUrl')=='https://api.tossmap.com' for d in dataset['distribution']))
        self.assertTrue(any(d.get('contentUrl')==BASE+'/data/sample.json' for d in dataset['distribution']))
        llms=Path('docs/llms.txt').read_text()
        self.assertIn(f'{BASE}/data/', llms)
        self.assertIn(f'{BASE}/data/license/', llms)
        self.assertIn('API for agents: https://api.tossmap.com/llms.txt — paid per call in USDC via x402; free coverage checks and 3 free searches/day. After that, searches cost $0.01, facility records $0.005, and the full dataset snapshot $2. A one-city snapshot costs $0.25 at GET https://api.tossmap.com/v1/snapshot/{metro} and returns every listing for one metro. Metro slugs are listed at https://api.tossmap.com/v1/coverage.', llms)
        self.assertIn('MCP server for agents: https://api.tossmap.com/mcp (Streamable HTTP; tools: search_facilities, get_facility, coverage).', llms)

    def test_data_license_page_terms(self):
        sitemap={u.text for u in ET.parse('docs/sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        self.assertIn(BASE+'/data/license/', sitemap)
        doc=read('/data/license/')
        self.assertEqual(doc.canonical,[BASE+'/data/license/'])
        self.assertEqual(doc.h1,1)
        text=norm(' '.join(doc.visible))
        self.assertIn('TossMap Data License v1.0', text)
        self.assertIn('Effective Nov 29, 2026', text)
        self.assertIn('Omni Development Partners', text)
        self.assertIn('CC BY 4.0', text)
        self.assertIn('TossMap (tossmap.com)', text)
        self.assertIn('toolshed+tossmap@mail.grokbot.com', text)
        self.assertIn('https://creativecommons.org/licenses/by/4.0/', doc.links)
        self.assertIn('competing directory', text.lower())
        self.assertIn('AI training', text)
        self.assertIn('as-is', text.lower())
        self.assertIn('confirm with the operator', text.lower())
        html=Path('docs/data/license/index.html').read_text()
        self.assertNotIn('0x80B72C', html)

    def test_displayed_counts_match_facilities_json(self):
        # Dec 31 2026: every count shown on the built site must equal data/facilities.json.
        import subprocess, sys
        r=subprocess.run([sys.executable, str(Path(__file__).with_name('check_counts.py'))], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__=='__main__': unittest.main(verbosity=2)
