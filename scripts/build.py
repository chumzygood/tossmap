import json,html,re,os,datetime,shutil,csv
from urllib.parse import quote, urlparse
BASE="https://tossmap.com"
D=json.load(open("data/facilities.json")); OUT="docs"
# Facility page paths (used so city FAQ answers link straight to each facility page).
for _m in D:
    for _f in _m["facilities"]:
        _f["_fp"]="/"+_m["st"].lower()+"/"+__import__("re").sub(r"[^a-z0-9]+","-",_m["city"].lower()).strip("-")+"/"+_f["slug"]+"/"
TODAY=datetime.date.today().isoformat()
# Sitemap lastmod for pages without dated listings: bump only when their content actually changes.
STATIC_LASTMOD="2026-11-29"
os.makedirs(OUT,exist_ok=True)  # Never remove existing published pages during a build.
from facility_questions import QUESTIONS, UNKNOWN
e=html.escape
slug=lambda s:re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
CSS="""*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,sans-serif;color:#1d2a24;background:#f7f8f6}
header,footer{background:#1f4d3a;color:#fff;padding:14px 20px}header a,footer a{color:#fff}main{max-width:900px;margin:0 auto;padding:20px}
a{color:#1f6b4d}.card{background:#fff;border:1px solid #dfe5e0;border-radius:8px;padding:16px;margin:14px 0}
.card h3{margin:0 0 6px}.meta{font-size:13px;color:#5b6b63}.crumbs{font-size:14px}
ul.grid{columns:3 200px;padding-left:18px}.note{background:#fff7e0;border-left:4px solid #e0b030;padding:10px 14px}.lead{margin:0 0 14px}.tags a{display:inline-block;margin:0 8px 6px 0}
.signup{background:#fff;border:1px solid #dfe5e0;border-radius:8px;padding:16px;margin:14px 0}
.signup h2{margin:0 0 6px;font-size:1.15em}.signup p{margin:0 0 10px}
.signup-form{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-end;margin:10px 0}
.signup-form label{flex:1 1 100%;font-size:14px}
.signup-form input[type=email]{flex:1 1 220px;font:inherit;padding:8px 10px;border:1px solid #c5d0ca;border-radius:6px}
.signup-form button{font:inherit;padding:8px 14px;border:0;border-radius:6px;background:#1f4d3a;color:#fff;cursor:pointer}
.signup .meta{margin:0}
.questions{width:100%;border-collapse:collapse;background:#fff}.questions th,.questions td{padding:12px;border:1px solid #dfe5e0;text-align:left;vertical-align:top;overflow-wrap:anywhere}.questions th{width:30%}dd{margin:0 0 12px}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #ad5700;outline-offset:3px}@media(max-width:600px){.questions,.questions tbody,.questions tr,.questions th,.questions td{display:block;width:100%}.questions thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.questions th{padding-bottom:4px;border-bottom:0}.questions td{padding-top:4px;border-top:0;margin-bottom:8px}} .answers h2{font-size:1.15em;margin:1.15em 0 6px}.answers p{margin:0 0 12px}a,.meta,p,li,dd,h1,h2,h3,.card,.answers{overflow-wrap:anywhere}a,.meta{word-break:break-word}img,iframe,video,pre,table{max-width:100%}pre{white-space:pre-wrap;overflow-x:auto}.facts{padding-left:18px}.facts li{margin:0 0 8px}.freshness{margin:0 0 14px}"""
open(f"{OUT}/style.css","w").write(CSS)
GC='<meta name="google-site-verification" content="jAhRn0yYvjC37jRpBEzda-xllydn360g3kgkVonTDKA" /><script data-goatcounter="https://tossmap.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
ICONS='<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">'
KIT_ACTION="https://app.kit.com/forms/10171028/subscriptions"
KIT_HOSTED="https://tossmap.kit.com/f14ed9078b"
def signup_form():
    return (f'<form class="signup-form" action="{KIT_ACTION}" method="post">'
            '<label for="newsletter-email">Email address</label>'
            '<input type="email" id="newsletter-email" name="email_address" required autocomplete="email" placeholder="you@example.com">'
            '<button type="submit">Sign me up</button></form>')
def signup_box():
    return ('<div class="signup" id="newsletter"><h2>Get local drop-off updates</h2>'
            '<p>Hazardous-waste days, new locations and a short weekly tip. Free, and you can unsubscribe anytime.</p>'
            +signup_form()+
            '<p class="meta">You will get a confirmation email first. We do not sell your email. <a href="/newsletter/">About the newsletter</a></p></div>')
# Material pages: keyword patterns matched against each listing's "accepts" text
MAT=[("paint","Paint","paint"),("e-waste","Electronics (e-waste)",r"e-waste|electronic|computer|tv|cell phone|monitor"),
     ("tires","Tires",r"\btires?\b"),("batteries","Batteries",r"batter"),("motor-oil","Motor oil",r"motor oil|automotive fluid|car fluid|used oil"),
     ("household-chemicals","Household chemicals",r"chemical|pesticide|solvent|cleaner")]
def mats(f):
    t=f["accepts"].lower()
    neg=re.findall(r"\((?:[^)]*?)(?:no|not)\s[^)]*\)|no [a-z ,]+",t)
    tt=re.sub(r"not accepted:[^.;]*","",t)
    for n in neg: tt=tt.replace(n,"")
    if "questions" in f:
        keys={"e-waste":"e_waste","motor-oil":"motor_oil","household-chemicals":"household_chemicals"}
        return [m for m in MAT if f["questions"][keys.get(m[0],m[0])]["answer"]=="yes"]
    return [m for m in MAT if re.search(m[2],tt)]
urls=[]
def ldscript(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace("<", "\\u003c")+"</script>"
def crumbs(items):
    vis='<p class="crumbs">'+" › ".join(f'<a href="{u}">{e(n)}</a>' for n,u in items)+"</p>"
    ld={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
    return vis,ld
# Hand-written titles/metas for pages that get Search Console impressions (Nov 24 review). Every claim is checked against the listing data;
# keep titles near 60 chars and metas near 155. Pages not listed here use the generated templates.
SEO_OVERRIDE={
 "/la/new-orleans/st-bernard-parish-ej-gore-pump-station-dump-site/":("St. Bernard Parish E.J. Gore Dump Site: daily hours & address",
   "E.J. Gore Pump Station dump site, 7701 E. Judge Perez Dr., St. Bernard Parish, LA: open daily 7am–3:45pm. Call Public Works about accepted materials."),
 # Dec 31 2026: query-matched titles/metas for top-10 facility pages (GSC Dec 1-30).
 "/az/tucson/pima-county-ina-road-waste-tire-collection-facility/":("Tucson tire disposal: Pima County Ina Road Waste Tire Facility",
   "Tire disposal in Tucson: Pima County Ina Road Waste Tire Collection Facility, 5301 W. Ina Rd. Mon–Fri 8am–4pm. On-road tires $30/ton (min $15); fees and holidays."),
 "/tx/austin/hutto-recycling-center-williamson-county/":("Hutto dump & recycling center: hours, paint & fees | TossMap",
   "Hutto Recycling Center (Williamson County), 600 Landfill Road: Mon–Fri 7am–5pm, Sat 7am–noon. Latex paint, used oil and batteries; no electronics or tires."),
 "/tx/austin/travis-county-1431-citizens-collection-center/":("Travis County 1431 Citizens Collection Center hours & fees | TossMap",
   "Travis County 1431 Citizens Collection Center, 2625 Woodall Dr, Cedar Park (Austin area): Thu–Sat 8am–3:50pm, household trash only, $4.33 per cubic yard."),
 # Dec 30 2026: query-matched titles/metas for near-top Cleveland, Detroit and Nashville metro and facility pages (GSC Dec 1-29).
 "/oh/cleveland/":("Cleveland recycling & hazardous waste drop-off sites | TossMap",
   "{cleveland_sites} official drop-off sites in the Cleveland, OH area for electronics, paint, tires, batteries, motor oil and household chemicals, with hours, fees and sources."),
 "/mi/detroit/":("Detroit dump, bulk, tire & hazardous waste drop-off | TossMap",
   "{detroit_sites} official drop-off sites in the Detroit, MI metro — DPW bulk/tire yards, SOCRRA Troy, ERG Livonia and Washtenaw HHW Northville — with hours, rules and sources."),
 "/mi/detroit/detroit-dpw-j-fons-yard/":("Detroit DPW J. Fons Yard: bulk & tire dump drop-off | TossMap",
   "Free bulk waste, yard waste and tire drop-off for Detroit residents at DPW J. Fons Yard, 6451 E. McNichols. Mon–Fri 8am–4pm, Sat 8am–12pm; ID required."),
 "/mi/detroit/detroit-dpw-southfield-yard/":("Detroit DPW Southfield Yard: free bulk & tire drop-off | TossMap",
   "Free bulk disposal, yard waste and up to 4 tires (no rims) for Detroit residents at DPW Southfield Yard, 12255 Southfield Rd. Mon–Sat hours, rules and ID info."),
 "/mi/detroit/socrra-recycling-drop-off-center-troy/":("SOCRRA Troy drop-off center: HHW, e-waste & appointments",
   "SOCRRA Recycling Drop-off Center, 995 Coolidge, Troy, MI: household hazardous waste and electronics drop-off for member communities, appointment rules and hours."),
 "/tn/nashville/":("Nashville convenience centers & recycling drop-offs | TossMap",
   "{nashville_sites} official Nashville-area convenience centers and recycling drop-offs for e-waste, oil, tires and HHW, with hours, fees and sources."),
 "/tn/nashville/east-convenience-center/":("Nashville East Convenience Center: hours, fees & drop-off",
   "East Convenience Center, 943A Doctor Richard G. Adams Dr, Nashville: hours, accepted recycling, electronics, paint, tires and HHW rules with official source."),
 "/tn/nashville/anderson-lane-convenience-center/":("Anderson Lane Convenience Center, Nashville: hours & drop-off",
   "Anderson Lane Convenience Center, 939A Anderson Ln, Madison (Nashville): Tue–Sat 8:30am–4:30pm. Recycling, compost and 3 bags + 1 bulk item free; fees for larger loads."),
 "/co/denver/eco-cycle-city-of-boulder-center-for-hard-to-recycle-materials-charm/":("Eco-Cycle CHaRM Boulder: hard-to-recycle & electronics drop-off",
   "Eco-Cycle/City of Boulder CHaRM, 6400 Arapahoe Rd, Boulder: electronics and hard-to-recycle drop-off, Mon-Sat 9am-5pm, no appointment, $3 facility fee."),
 # Dec 29 2026: Maricopa County Tire Collection Site ranks position 1 for "tire disposal phoenix" and "tires disposal near me" (Dec 1-28, 0 clicks).
 "/az/phoenix/maricopa-county-tire-collection-site-mesa/":("Tire disposal Phoenix: Maricopa County Tire Collection Site, Mesa",
   "Tire disposal in the Phoenix area: Maricopa County Tire Collection Site, 11400 E. Pecos Rd, Mesa. Mon-Sat 6am-3:30pm; program tires no charge if requirements are met."),
 # Dec 5 2026: shorten the four longest facility titles (69-70 characters) to under 60.
 # Dec 18 2026 weekly SEO pass: shorten the longest titles (69-70 characters) to 65 or fewer.
 "/":("TossMap: where to dump paint, hazardous waste, e-waste & tires",
   "Find official drop-off sites for paint, chemicals, batteries, electronics and tires in 50+ US metros: addresses, hours, fees and sources, checked regularly."),
 # Dec 24 2026 CTR pass: match titles/metas to the queries Search Console shows (Nov 26-Dec 22).
 # /batteries/ ranks ~1.8 for "household battery disposal" (4 impressions, 0 clicks); /paint/ shows for "old paint disposal near me";
 # /ga/atlanta/ shows for "recycle center atlanta ga" and similar (43 impressions, 0 clicks, position ~87).
 "/batteries/":("Household battery disposal & recycling near me | TossMap",
   "Household battery disposal near you: {batteries_sites} official drop-off sites in {batteries_metros} US metros. See which battery types each site takes, plus hours and source links."),
 "/paint/":("Old paint disposal near me: {paint_sites} official drop-off sites | TossMap",
   "Where to dispose of old paint near you: {paint_sites} official drop-off sites in {paint_metros} US metros. Some take only oil-based paint; each listing says what it accepts."),
 # Dec 31 2026 intent pass (GSC Dec 3-30): /md/baltimore/ disclosed queries are recycling-center searches
 # ("md recycling center", "baltimore county recycling center", "recycle center baltimore"); /ca/fresno/ disclosed
 # queries are mostly antifreeze, coolant and automotive-fluid disposal. Counts are filled from facilities.json.
 "/md/baltimore/":("Baltimore & Baltimore County recycling drop-off | TossMap",
   "{baltimore_sites} official drop-off sites in Baltimore City and Baltimore County for recycling, paint, electronics, tires and motor oil, with hours, fees and residency rules."),
 "/ca/fresno/":("Fresno antifreeze, paint & recycling drop-off | TossMap",
   "{fresno_sites} drop-off sites in the Fresno and Clovis area for antifreeze, automotive fluids, paint, electronics and tires. Compare hours, limits, fees and sources."),
 "/ga/atlanta/":("Atlanta recycling & drop-off centers for paint, e-waste & tires",
   "6 official drop-off sites in the Atlanta, GA area, including CHaRM, Sandy Springs and Roswell, for paint, electronics, tires and batteries, with hours and fees."),
 # Dec 25 2026 CTR pass: next highest-impression zero-click pages (Nov 26-Dec 24), skipping /batteries/, /paint/ and /ga/atlanta/.
 # Off-topic queries (SF6 on San Diego, HI-5 on Hawaii, WM Denver East, Poway/San Marcos/Carlsbad) are not used in titles.
 "/ca/san-diego/":("San Diego e-waste drop-off & TV recycling | TossMap",
   "San Diego e-waste drop-off and TV recycling: 4 official sites, including Miramar Recycling Center, plus paint, tires and hazardous waste, with hours and sources."),
 "/ca/":("California recycling & e-waste drop-off sites | TossMap",
   "30 official drop-off sites in 7 California metros, including Los Angeles, San Diego and San Francisco, for e-waste, paint, tires and hazardous waste."),
 "/co/denver/":("Denver recycling & paint disposal drop-off sites | TossMap",
   "9 official Denver-area drop-off sites, including Cherry Creek, Boulder and Arvada, for paint disposal, recycling, electronics, tires and hazardous waste, with hours and fees."),
 "/co/":("Colorado waste & recycling drop-off sites | TossMap",
   "Colorado waste drop-off: {colorado_sites} official sites in the Denver metro for paint, electronics, tires, batteries, motor oil and household chemicals, with source links."),
 "/hi/":("Hawaii recycling on Oahu: Waipahu & Kapahulu | TossMap",
   "19 official Hawaii drop-off sites on Oahu, including Waipahu Convenience Center on Waipahu Depot Street and T&N Computer Recycling on Kapahulu Avenue."),
 "/va/richmond/henrico-county-e-cycling-shredding-event-western-government-center/":("Henrico County paper shredding & e-cycling event | TossMap",
   "Henrico County E-Cycling & Paper Shredding Event, Western Government Center, 4301 E. Parham Road. Held Sat Dec 12, 2026, 10am-1pm, for county residents."),
 "/la/new-orleans/":("Where to dump e-waste, tires & batteries in New Orleans | TossMap",
   "{new_orleans_sites} official drop-off sites in New Orleans, LA for electronics, tires, batteries, motor oil: addresses, hours, fees and source links, last checked 2026-12-18."),
 "/co/denver/veolia-colorado-hhw-recycling-center-henderson/":("Veolia Colorado HHW Recycling Center, Henderson: Denver CO",
   "Veolia Colorado Household Hazardous Waste Recycling Center in the Denver, CO area: hours, fees, accepted materials and official source. Checked 2026-12-18."),
 "/ca/fresno/cedar-avenue-recycling-transfer-station-carts/":("Cedar Avenue Recycling & Transfer Station (CARTS), Fresno CA",
   "Cedar Avenue Recycling & Transfer Station – tires & e-waste in Fresno, CA: hours, fees, rules and official source. Takes electronics and tires."),
 "/md/baltimore/quarantine-road-landfill-residential-recycling-center/":("Quarantine Road Landfill & Recycling Center, Baltimore MD",
   "Quarantine Road Landfill & Residential Recycling Center in Baltimore, MD: hours, fees, rules and official source. Takes electronics, tires and motor oil."),
 "/dc/washington/dpw-special-waste-collection-event-rfk-stadium-lot-8/":("DPW Special Waste Event, RFK Stadium Lot 8, Washington DC",
   "DPW Special Waste Collection Event – RFK Stadium Lot 8 in Washington, DC: date, hours, accepted materials, registration and official source."),
 "/va/richmond/chesterfield-county-shred-e-cycle-hhw-event-fairgrounds/":("Chesterfield Shred, E-Cycle & HHW Event, Richmond VA",
   "Chesterfield County Shred, E-Cycle & HHW Recycling Event in the Richmond, VA area: dates, hours, accepted materials and official source."),
 "/or/portland/":("Portland, OR battery, paint & hazardous waste disposal | TossMap",
   "Battery, paint and household hazardous waste disposal in Portland, OR: Metro Central (NW 61st Ave) and Metro South (Oregon City). Hours, limits, fees, sources."),
 "/tx/dallas/":("Dallas tire, e-waste, paint & battery drop-off sites | TossMap",
   "Dallas, TX drop-offs: tires and electronics at McCommas Bluff and 3 transfer stations; paint and batteries at the Dallas County Home Chemical Center."),
 "/ca/san-francisco/":("San Francisco paint, battery & HHW disposal (Recology) | TossMap",
   "Recology SF Household Hazardous Waste Facility, 501 Tunnel Ave: paint, batteries, motor oil and chemicals, Thu–Sat 8am–4pm. SF residents only; ID required."),
 "/ne/omaha/":("Under the Sink Omaha: hazardous waste & paint drop-off | TossMap",
   "Omaha's household hazardous waste drop-off is Under the Sink, 4001 S 120th St: paint, batteries, motor oil and chemicals for Douglas and Sarpy County homes."),
 "/ne/omaha/under-the-sink/":("Under The Sink Omaha: hours, accepted items & fees | TossMap",
   "Under The Sink, 4001 S 120th St, Omaha: household chemical drop-off for Douglas & Sarpy County homes. Paint, batteries, motor oil; Wed–Fri, Sat by appointment."),
 "/oh/cincinnati/cincinnati-recycling-reuse-hub/":("Cincinnati recycling center: Recycling & Reuse Hub | TossMap",
   "Cincinnati Recycling & Reuse Hub, 911 Evans St, a recycling center for electronics, TVs, tires and batteries. Tue, Thu, Sat hours; fees. Closed Dec 22-Jan 1."),
 "/tx/fort-worth/environmental-collection-center/":("Fort Worth Environmental Collection Center hours | TossMap",
   "Fort Worth Environmental Collection Center, 6400 Bridge St: paint, batteries, auto fluids, cleaners and pool chemicals. Thu–Fri 11am–7pm, Sat 9am–3pm."),
 "/ca/los-angeles/ucla-s-a-f-e-collection-center/":("UCLA S.A.F.E. Center: free HHW & e-waste drop-off, LA | TossMap",
   "UCLA S.A.F.E. Collection Center, 550 Charles E Young Dr: free drop-off for paint, motor oil, e-waste, batteries and sharps. Fri, Sat, first Sun 9am–3pm."),
 "/nc/raleigh/south-wake-multi-material-recycling-facility/":("South Wake Recycling Facility, Apex: e-waste & oil | TossMap",
   "South Wake Multi-Material Recycling Facility, 6130 Old Smithfield Rd, Apex, NC: electronics, large appliances, motor oil and antifreeze. Mon–Sat 8am–4pm."),
 "/ca/sacramento/":("Sacramento tire, e-waste & hazardous waste drop-offs | TossMap",
   "Sacramento-area drop-offs: free resident tires (4/day) and e-waste at Kiefer Landfill; paint, batteries and chemicals at NARS, Fruitridge Rd and Elk Grove."),
 "/ca/san-jose/santa-clara-county-hhw-san-jose/":("Santa Clara County Household Hazardous Waste, San Jose | TossMap",
   "Santa Clara County HHW in San Jose: free, by appointment Thu–Sat with proof of residency; address given after booking. Paint, batteries, chemicals, auto fluids."),
 "/or/portland/metro-south-hazardous-waste/":("Metro South Hazardous Waste, Oregon City: free drop-off | TossMap",
   "Metro South Hazardous Waste, 2001 Washington St, Oregon City: free household drop-off for paint, chemicals, batteries and bulbs. Daily 9am–4pm, 35 gal limit."),
 "/va/richmond/henrico-springfield-road-public-use-area-west-end/":("Henrico Springfield Road Public Use Area: hours, fees | TossMap",
   "Henrico Springfield Road Public Use Area, 10600 Fords Country Lane, Glen Allen: 7:30am–7pm, $5/trip, free oil, gas, antifreeze, oil-based paint. Residents only."),
 "/fl/jacksonville/":("Jacksonville Household Hazardous Waste Facility: hours | TossMap",
   "Jacksonville Household Hazardous Waste Facility, 2675 Commonwealth Ave: Tue–Sat 8am–5pm, free for Duval residents. Paint, motor oil, batteries, bulbs, e-waste."),
 # Dec 27 2026 CTR pass: next highest-impression zero-click pages (Nov 28-Dec 26), skipping pages changed in the Dec 24/Dec 25 CTR passes.
 # /ca/sacramento/ left alone: its query impressions are SF6 cylinder recycling and unrelated recyclers (BAS, Taft), not these listings.
 # Off-topic queries not used: "device terms honolulu"; "cw recycling indianapolis"; "iron city express"; Tradebe (Chicago); "recycle for cash" and Goodwill Powhatan (Richmond).
 # /tx/fort-worth/ top query "antifreeze recycling near me" is not used: no Fort Worth listing names antifreeze.
 "/hi/honolulu/":("Kaneohe recycling & Honolulu e-waste drop-off | TossMap",
   "Kaneohe recycling: T&N Computer Recycling on Ala Loa Street takes covered electronics. 19 official Honolulu drop-off sites, with hours, fees and source links."),
 "/in/indianapolis/":("Indianapolis TV & e-waste disposal drop-off | TossMap",
   "TV and e-waste disposal in Indianapolis: RecycleForce, 816 N. Sherman Drive, takes TVs and electronics. 4 official drop-off sites, with hours and sources."),
 "/pa/pittsburgh/":("Pittsburgh recycling drop-off sites & Noble Environmental",
   "Recycling in Pittsburgh: 4 official drop-off sites, including Noble Environmental at 3001 Railroad St, plus city sites for tires and yard waste."),
 "/il/chicago/":("Chicago paint disposal & household drop-off sites | TossMap",
   "Chicago paint disposal drop-off sites: 3 official locations. The North Branch facility takes oil-based paint, chemicals and electronics. Hours and sources."),
 "/tx/austin/":("Austin hazardous waste disposal drop-off sites | TossMap",
   "Austin hazardous waste disposal: 4 official drop-off sites, including the Recycle & Reuse Drop-off Center for paint, chemicals, batteries and automotive fluids."),
 "/tx/fort-worth/":("Fort Worth recycling & motor oil drop-off sites | TossMap",
   "Recycling services in Fort Worth: 5 official drop-off sites. City drop-off stations take motor oil, paint, tires and electronics for residents, with sources."),
 "/va/richmond/":("Recycling in Richmond, VA: drop-off sites | TossMap",
   "Recycling in Richmond, VA: 29 official drop-off sites in the Richmond area for paint, electronics, tires and batteries, with hours, fees and source links."),
 "/il/chicago/household-chemicals-computer-recycling-facility/":("1150 N North Branch St: Chicago chemical & computer recycling",
   "Household Chemicals & Computer Recycling Facility, 1150 N North Branch St, Chicago, IL 60642. Chemicals, oil-based paint, computers and electronics."),
 "/ok/tulsa/the-met-central-tulsa-recycling-center/":("The M.e.t. recycling center, Tulsa: hours & drop-off",
   "The M.e.t. Central Tulsa Recycling Center, 3825 S. 79th E. Ave, daily 9:30am-3:30pm. A Tulsa recycling center for electronics, batteries and motor oil."),
 # Dec 25 2026 weekly SEO pass: shorten titles over 65 characters (meta descriptions unchanged).
 "/nc/":("NC hazardous waste, paint & e-waste drop-off sites | TossMap",
   "12 official drop-off sites in North Carolina (Charlotte, Raleigh) for paint, electronics, tires and more, with source links."),
 "/ca/los-angeles/":("Los Angeles, CA paint, e-waste & battery drop-off sites | TossMap",
   "6 official drop-off sites in Los Angeles, CA for paint, electronics, batteries, motor oil: addresses, hours, fees and source links, last checked 2026-11-02."),
 "/va/virginia-beach/":("Virginia Beach, VA paint, e-waste & tire drop-off sites | TossMap",
   "5 official drop-off sites in Virginia Beach, VA for paint, electronics, tires, batteries: addresses, hours, fees and source links, last checked 2026-12-10."),
 "/ut/salt-lake-city/":("Salt Lake City, UT paint, e-waste & tire drop-off | TossMap",
   "4 official drop-off sites in Salt Lake City, UT for paint, electronics, tires, batteries: addresses, hours, fees and source links, last checked 2026-12-12."),
 "/oh/cincinnati/":("Cincinnati, OH e-waste, tire & battery drop-off sites | TossMap",
   "2 official drop-off sites in Cincinnati, OH for electronics, tires, batteries, motor oil: addresses, hours, fees and source links, last checked 2026-12-10."),
 "/ma/":("Massachusetts hazardous waste, paint & e-waste drop-off | TossMap",
   "3 official drop-off sites in Massachusetts (Boston) for paint, electronics, tires, batteries, motor oil and household chemicals, with source links."),
 # Dec 7 2026 on-page SEO: titles/metas re-checked against official sources the same day.
 "/tx/el-paso/citizen-collection-station-eastside/":("Citizen Collection Station Eastside, El Paso: hours | TossMap",
   "Citizen Collection Station Eastside, 3500 Confederate Dr, El Paso: Tue–Sat 8am–4pm. Household hazardous waste, including paint and motor oil (5 gal/month)."),
 "/oh/columbus/swaco-household-hazardous-waste-drop-off/":("SWACO Household Hazardous Waste Drop-Off Center, Columbus | TossMap",
   "SWACO household hazardous waste drop-off, 645 E 8th Ave, Columbus: Mon–Fri 9am–5pm, 1st Sat 9am–2pm. Most items free for Franklin County; fee for latex paint."),
 "/tx/fort-worth/southeast-drop-off-station/":("Southeast Drop-Off Station, Fort Worth: hours, recycling | TossMap",
   "Southeast Drop-Off Station, 5150 Martin Luther King Fwy: Tue–Fri 8am–5pm, Sat 8am–noon. Tires, TVs, paint, chemicals, batteries, appliances and recycling."),
 "/hi/honolulu/wahiawa-convenience-center/":("Wahiawa (Wahiawā) Convenience Center, Oahu: hours, limits | TossMap",
   "Wahiawa (Wahiawā) Convenience Center, 71-129 Wilikina Drive: daily 7am–6pm, closed Christmas and New Year's Day. Residents only; no green waste."),
 "/ga/atlanta/charm-center-for-hard-to-recycle-materials/":("CHaRM Atlanta, Center for Hard to Recycle Materials: hours | TossMap",
   "CHaRM Atlanta, Center for Hard to Recycle Materials, 1110 Hill St SE: by appointment Tue and Thu 9am–2pm, Sat 8am–2pm."),
}
# Jan 1 2027 weekly pass: SEO fixes and updated counts.
SEO_OVERRIDE.update({
 '/ca/':('California recycling & e-waste drop-off sites | TossMap', '31 official drop-off sites in 7 California metros, including Los Angeles, San Diego and San Francisco, for e-waste, paint, tires and hazardous waste.'),
 '/hi/honolulu/':('Kaneohe recycling & Honolulu e-waste drop-off | TossMap', 'Kaneohe recycling: T&N Computer Recycling on Ala Loa Street takes covered electronics. 20 official Honolulu drop-off sites, with hours, fees and source links.'),
 '/hi/':('Hawaii recycling on Oahu: Waipahu & Kapahulu | TossMap', '20 official Hawaii drop-off sites on Oahu, including Waipahu Convenience Center on Waipahu Depot Street and T&N Computer Recycling on Kapahulu Avenue.'),
 '/il/chicago/':('Chicago paint disposal & household drop-off sites | TossMap', 'Chicago paint disposal drop-off sites: 4 official locations. The North Branch facility takes oil-based paint, chemicals and electronics. Hours and sources.'),
 '/oh/cleveland/':('Cleveland recycling & hazardous waste drop-off sites | TossMap', '{cleveland_sites} official drop-off sites in the Cleveland, OH area for electronics, paint, tires, batteries, motor oil and household chemicals, with hours, fees and sources.'),
 '/va/richmond/':('Recycling in Richmond, VA: drop-off sites | TossMap', 'Recycling in Richmond, VA: 30 official drop-off sites in the Richmond area for paint, electronics, tires and batteries, with hours, fees and source links.'),
 '/dc/':('DC hazardous waste & e-waste drop-off | TossMap', '4 official drop-off sites in District of Columbia (Washington) for paint, electronics, tires, batteries, motor oil and household chemicals, with source links.'),
 '/ga/atlanta/charm-center-for-hard-to-recycle-materials/':('CHaRM Atlanta: hours & drop-off rules | TossMap', 'CHaRM Atlanta, Center for Hard to Recycle Materials, 1110 Hill St SE: by appointment Tue and Thu 9am–2pm, Sat 8am–2pm.'),
 '/tx/austin/travis-county-1431-citizens-collection-center/':('Travis County 1431 Collection Center: hours & fees | TossMap', 'Travis County 1431 Citizens Collection Center, 2625 Woodall Dr, Cedar Park (Austin area): Thu–Sat 8am–3:50pm, household trash only, $4.33 per cubic yard.'),
 '/ca/riverside/':('Riverside, CA paint, e-waste & battery drop-off | TossMap', '4 official drop-off sites in Riverside, CA for paint, electronics, tires, batteries: addresses, hours, fees and source links, last checked 2027-01-01.'),
 '/hi/honolulu/wahiawa-convenience-center/':('Wahiawa (Wahiawā) Convenience Center, Oahu | TossMap', "Wahiawa (Wahiawā) Convenience Center, 71-129 Wilikina Drive: daily 7am–6pm, closed Christmas and New Year's Day. Residents only; no green waste."),
 '/mo/st-louis/':('St. Louis paint, e-waste & battery drop-off | TossMap', '4 official drop-off sites in St. Louis, MO for paint, electronics, batteries, motor oil: addresses, hours, fees and source links, last checked 2026-12-18.'),
 '/nm/albuquerque/':('Albuquerque paint, tire & battery drop-off | TossMap', '4 official drop-off sites in Albuquerque, NM for paint, tires, batteries, motor oil: addresses, hours, fees and source links, last checked 2026-12-01.'),
 '/co/denver/':('Denver recycling & paint disposal drop-off sites | TossMap', '9 official Denver-area drop-off sites, including Cherry Creek, Boulder and Arvada, for paint, recycling, electronics, tires and hazardous waste; hours and fees.'),
 '/tn/nashville/anderson-lane-convenience-center/':('Anderson Lane Convenience Center, Nashville: hours & drop-off', 'Anderson Lane Convenience Center, 939A Anderson Ln, Madison (Nashville): Tue–Sat 8:30am–4:30pm. Recycling and compost; 3 bags + 1 bulk item free.'),
 '/az/phoenix/maricopa-county-tire-collection-site-mesa/':('Tire disposal Phoenix: Maricopa County Tire Collection Site, Mesa', 'Tire disposal in the Phoenix area: Maricopa County Tire Collection Site, 11400 E. Pecos Rd, Mesa. Mon–Sat 6am–3:30pm; program tires no charge if eligible.'),
 '/az/tucson/pima-county-ina-road-waste-tire-collection-facility/':('Tucson tire disposal: Pima County Ina Road Waste Tire Facility', 'Tire disposal in Tucson: Pima County Ina Road Waste Tire Collection Facility, 5301 W. Ina Rd. Mon–Fri 8am–4pm. On-road tires $30/ton (min $15).'),
 '/ca/san-diego/':('San Diego e-waste drop-off & TV recycling | TossMap', 'San Diego e-waste drop-off and TV recycling: 4 official sites, including Miramar Recycling Center, plus paint, tires and hazardous waste; hours and sources.'),
 '/mi/detroit/socrra-recycling-drop-off-center-troy/':('SOCRRA Troy drop-off center: HHW, e-waste & appointments', 'SOCRRA Recycling Drop-off Center, 995 Coolidge, Troy, MI: household hazardous waste and electronics for member communities; appointment rules and hours.'),
})

# City pages whose main facility has a well-known name people search for: H1 and first FAQ name it (data comes from that listing).
CITY_NAMED={("NE","Omaha"):"Under The Sink"}
# Visible H1 only; does not rename the listing in breadcrumbs, cards or JSON-LD.
H1_OVERRIDE={
 "/md/baltimore/":"Recycling centers and drop-off sites in Baltimore, MD",
 "/ca/fresno/":"Where to drop off paint, antifreeze, tires and e-waste in Fresno, CA",
 "/or/portland/metro-south-hazardous-waste/":"Metro South Hazardous Waste drop-off (Oregon City, Portland metro)",
 "/fl/jacksonville/":"Jacksonville Household Hazardous Waste Facility: where to drop off paint, e-waste and chemicals",
 "/ca/san-jose/santa-clara-county-hhw-san-jose/":"Santa Clara County Household Hazardous Waste drop-off, San Jose",
 "/tx/el-paso/citizen-collection-station-eastside/":"Citizen Collection Station Eastside (El Paso): hazardous waste drop-off",
 "/tx/fort-worth/southeast-drop-off-station/":"Southeast Drop-Off Station (Fort Worth recycling and drop-off)",
 "/oh/cincinnati/cincinnati-recycling-reuse-hub/":"Cincinnati Recycling & Reuse Hub: hours, fees and what it takes",
 "/hi/honolulu/wahiawa-convenience-center/":"Wahiawā (Wahiawa) Convenience Center",
 "/ga/atlanta/charm-center-for-hard-to-recycle-materials/":"CHaRM: Center for Hard to Recycle Materials (Atlanta)",
}
# Optional sourced intro under the H1 (HTML). Used for spelling/disambiguation links only.
PAGE_INTRO={
 "/md/baltimore/":'<p>This page lists recycling and waste drop-off sites in Baltimore City and Baltimore County, including the Baltimore County sites in White Marsh, Cockeysville and Halethorpe.</p>',
 "/ca/fresno/":'<h2>Where can I drop off antifreeze or automotive fluids near Fresno?</h2><p><a href="/ca/fresno/city-of-clovis-hhw-drop-off-center/">City of Clovis HHW Drop-Off Center</a> accepts antifreeze (up to 5 gallons) and is free for residential waste. <a href="/ca/fresno/environmental-compliance-center/">Environmental Compliance Center</a> in Fresno accepts automotive fluids and is free for residents. Confirm current rules with the official source before you go.</p>',
 "/hi/honolulu/wahiawa-convenience-center/":'<p>This City and County of Honolulu drop-off is also written as Wahiawa Convenience Center (without the macron over the last a).</p>',
 "/hi/honolulu/waimanalo-convenience-center/":'<p>Looking for the <a href="/hi/honolulu/wahiawa-convenience-center/">Wahiawa Convenience Center</a>? That is a separate City and County of Honolulu drop-off on Wilikina Drive, not this Waimānalo site.</p>',
}
def fix_mailto(path):
    return "mailto:toolshed@mail.grokbot.com?subject="+quote(f"TossMap fix: {path}", safe="")
def _metro_n(st, city):
    return sum(len(m["facilities"]) for m in D if m["st"]==st and m["city"]==city)
def _state_n(st):
    return sum(len(m["facilities"]) for m in D if m["st"]==st)
def _mat_n(key):
    fs=[(m,f) for m in D for f in m["facilities"] if f["questions"][key]["answer"]=="yes"]
    return len(fs), len({id(m) for m,_ in fs})
_ps,_pm=_mat_n("paint"); _bs,_bm=_mat_n("batteries")
COUNT_TOKENS={
 "paint_sites":_ps, "paint_metros":_pm, "batteries_sites":_bs, "batteries_metros":_bm,
 "detroit_sites":_metro_n("MI","Detroit"), "nashville_sites":_metro_n("TN","Nashville"),
 "new_orleans_sites":_metro_n("LA","New Orleans"), "colorado_sites":_state_n("CO"),
 "baltimore_sites":_metro_n("MD","Baltimore"), "fresno_sites":_metro_n("CA","Fresno"),
 "cleveland_sites":_metro_n("OH","Cleveland"),
}
def fill_counts(text):
    """Replace {name_sites}/{name_metros} placeholders with counts computed from facilities.json."""
    return re.sub(r"\{([a-z_]+_(?:sites|metros))\}", lambda mm: str(COUNT_TOKENS[mm.group(1)]), text)
def page(path,title,desc,body,graph=(),checked=None):
    title,desc=SEO_OVERRIDE.get(path,(title,desc))
    title,desc=fill_counts(title),fill_counts(desc)
    body=fill_counts(body)
    urls.append((path,checked or STATIC_LASTMOD)); p=f"{OUT}{path}"+("index.html" if path.endswith("/") else "")
    os.makedirs(os.path.dirname(p),exist_ok=True)
    ld=ldscript({"@context":"https://schema.org","@graph":list(graph)}) if graph else ""
    foot=f"Data from official government and operator sources{', checked '+checked if checked else ''}. Always confirm with the source before driving."
    open(p,"w").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="TossMap"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}">
{ICONS}<link rel="stylesheet" href="/style.css">{ld}
{GC}</head><body><header><a href="/"><strong>TossMap</strong></a> · where to toss hazardous waste, paint, e-waste &amp; tires · <a href="/newsletter/">Newsletter</a></header><main>{body}</main>
<footer>{foot} · <a href="/data/">Data</a> · <a href="/newsletter/">Newsletter</a> · <a href="/privacy.html">Privacy</a> · <a href="/embed/">Embed widget</a> · <a href="/for-cities/">For cities</a> · <a href="/partners/">Partners</a> · <a href="{fix_mailto(path)}">Suggest a fix or leave a review</a> · <a href="mailto:toolshed@mail.grokbot.com">Support</a></footer></body></html>""")
states={}
for m in D: states.setdefault((m["state"],m["st"]),[]).append(m)
cpath=lambda m:f"/{slug(m['st'])}/{slug(m['city'])}/"
fpath=lambda f,m:cpath(m)+f["slug"]+"/"

# ---------------------------------------------------------------------------
# Dec 28 2026 striking-distance pass. Search Console (Nov 30-Dec 27, dataState all):
# these facility pages sit at average positions ~6-31 with impressions but almost no clicks.
# Each gets a quick-reference block and query-matched questions built ONLY from that
# listing's own fields, plus descriptive internal links from the home page, its city page,
# the material hubs that list it and the other facility pages in its metro.
# FAQPage JSON-LD is left as the standard 12-question set (tests check it); the new
# questions are visible HTML only.
STRIKING={
 "/mi/detroit/detroit-dpw-j-fons-yard/":"Detroit DPW J. Fons Yard bulk and tire drop-off",
 "/mi/detroit/detroit-dpw-southfield-yard/":"Detroit DPW Southfield Yard bulk and tire drop-off",
 "/mi/detroit/socrra-recycling-drop-off-center-troy/":"SOCRRA Recycling Drop-off Center Troy (HHW & appointments)",
 "/tn/nashville/east-convenience-center/":"Nashville East Convenience Center hours and drop-off",
 "/tn/nashville/anderson-lane-convenience-center/":"Anderson Lane Convenience Center, Madison (Nashville)",
 "/oh/cleveland/shaker-heights-public-works/":"Shaker Heights Public Works drop-off (tires, batteries, HHW)",
 "/oh/cleveland/ret3-job-corp-electronics-drop-off/":"RET3 Job Corp. electronics drop-off, Cleveland",
 "/ca/san-jose/smart-station-recycling-center-sunnyvale/":"SMaRT Station hours and drop-off rules (Sunnyvale)",
 "/tx/houston/environmental-service-center-south/":"Environmental Service Center South hours, Houston",
 "/il/chicago/swalco-gurnee-household-chemical-waste-drop-off/":"SWALCO Gurnee household chemical waste drop-off",
 "/ga/atlanta/charm-dekalb/":"Live Thrive CHaRM DeKalb drop-off (Decatur)",
 "/oh/columbus/georgesville-waste-and-reuse-convenience-center/":"Georgesville Road convenience center, Columbus",
 "/az/phoenix/north-gateway-transfer-station/":"City of Phoenix North Gateway Transfer Station",
 "/va/richmond/east-richmond-road-convenience-center/":"East Richmond Road Convenience Center",
 "/co/denver/rooney-road-recycling-center/":"Rooney Road Recycling Center hours and fees",
 "/co/denver/cherry-creek-recycling-and-compost-drop-off/":"Cherry Creek Recycling and Compost Drop-off, Denver",
 "/ca/los-angeles/s-a-f-e-center-washington-blvd/":"S.A.F.E. Center on Washington Blvd, Los Angeles",
 "/ma/boston/cambridge-dpw-recycling-center/":"Cambridge DPW Recycling Center, 147 Hampshire St",
 "/ca/fresno/environmental-compliance-center/":"Environmental Compliance Center, Fresno",
 "/mo/st-louis/st-louis-county-hhw-south/":"St. Louis County HHW South (Hoffmeister Ave)",
 "/ca/san-jose/santa-clara-county-hhw-san-jose/":"Santa Clara County HHW drop-off, San Jose",
 "/ca/san-diego/oceanside-household-hazardous-waste-facility/":"Oceanside Household Hazardous Waste Facility",
 "/fl/orlando/mcleod-road-transfer-station/":"McLeod Road Transfer Station, Orlando",
 "/az/tucson/sahuarita-transfer-station-pima-county/":"Sahuarita Transfer Station (Pima County)",
 "/la/new-orleans/liberty-tire-recycling-new-orleans/":"Liberty Tire Recycling, New Orleans",
 "/hi/honolulu/waimanalo-convenience-center/":"Waimanalo Convenience Center hours",
 "/va/richmond/dinwiddie-convenience-center/":"Dinwiddie Convenience Center hours",
 # Dec 31 2026: top-10 facility pages (GSC Dec 1-30) re-verified against official sources.
 "/az/tucson/pima-county-ina-road-waste-tire-collection-facility/":"Pima County Ina Road Waste Tire Collection Facility, Tucson (tire disposal hours & fees)",
 "/tx/austin/hutto-recycling-center-williamson-county/":"Hutto Recycling Center (Williamson County) hours, paint & fees",
 "/tx/austin/travis-county-1431-citizens-collection-center/":"Travis County 1431 Citizens Collection Center hours & fees (Cedar Park)",
}
 # Jan 1 2027: re-verified against St. Bernard Parish Public Works.
STRIKING["/la/new-orleans/st-bernard-parish-ej-gore-pump-station-dump-site/"]="St. Bernard Parish E.J. Gore Pump Station dump site: daily hours and address"
STRIKING_INDEX={}
for _m in D:
    for _f in _m["facilities"]:
        _p=fpath(_f,_m)
        if _p in STRIKING: STRIKING_INDEX[_p]=(_f,_m)
_missing=[p for p in STRIKING if p not in STRIKING_INDEX]
if _missing: raise SystemExit(f"STRIKING paths not found: {_missing}")

def _short_name(f): return re.sub(r"\s*\([^)]*\)","",f["name"]).strip()
def _yn(f,key): return (f["questions"].get(key) or {}).get("answer","")
def _dot(s):
    s=(s or "").strip()
    return s if not s or s[-1] in ".!?" else s+"."

def quick_reference(f,m):
    fp=fpath(f,m)
    if fp not in STRIKING: return ""
    fees=(f.get("fees") or "").strip()
    if not fees:
        fc=_yn(f,"fee_charged")
        fees={"yes":"The source records that a fee is charged but does not list the amount; check the official source.",
              "no":"The source records no fee for the listed service."}.get(fc,"Not stated by source; check the official source.")
    items=[("Address",f.get("address")),("Hours",f.get("hours")),("Fees",fees),
           ("Accepted materials",f.get("accepts")),("Eligibility, ID and other notes",f.get("notes"))]
    rows="".join(f"<dt><strong>{e(k)}</strong></dt><dd>{e(v.strip())}</dd>" for k,v in items if v and v.strip())
    return (f'<section class="card" id="quick-reference"><h2>{e(_short_name(f))}: quick reference</h2><dl>{rows}</dl>'
            f'<p class="meta">Taken from this listing\'s official source, last checked {e(f["checked"])}. <a href="{e(f["source"])}" rel="noopener">Check the official source</a> before you go.</p></section>')

def striking_questions(f,m):
    fp=fpath(f,m)
    if fp not in STRIKING: return ""
    n=_short_name(f); qas=[]
    if f.get("hours"): qas.append((f"What are the hours at {n}?",f"{n} hours: {_dot(f['hours'])}"))
    if f.get("address"): qas.append((f"Where is {n}?",f"{n} is at {_dot(f['address'])}"))
    fees=(f.get("fees") or "").strip()
    if fees: qas.append((f"What does it cost to drop off at {n}?",f"Fees: {_dot(fees)}"))
    elif _yn(f,"fee_charged")=="yes": qas.append((f"What does it cost to drop off at {n}?","The source records that a fee is charged but does not list the amount. Check the official source for current fees."))
    ap=_yn(f,"appointment_required")
    if ap in ("yes","no"):
        qas.append((f"Do I need an appointment at {n}?",("Yes, the source says an appointment is required." if ap=="yes" else "No, the source says no appointment is needed.")+(f" Hours: {_dot(f['hours'])}" if f.get("hours") else "")))
    ro=_yn(f,"residents_only")
    if ro in ("yes","no") or f.get("notes"):
        lead={"yes":"Residents only: yes. ","no":"Residents only: no. "}.get(ro,"")
        qas.append((f"Who can use {n}?",(lead+(f"Notes: {_dot(f['notes'])}" if f.get("notes") else "")).strip()))
    if f.get("accepts"): qas.append((f"What does {n} accept?",f"Accepted materials: {_dot(f['accepts'])}"))
    return (f'<h2>Questions about {e(n)}</h2>'+"".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q,a in qas)
            +f'<p class="meta">Answers repeat this listing\'s source-backed details, last checked {e(f["checked"])}.</p>')

def _striking_in_city(m, exclude=None):
    return [(f,fpath(f,m)) for f in m["facilities"] if fpath(f,m) in STRIKING and fpath(f,m)!=exclude]

def city_striking_links(m):
    xs=_striking_in_city(m)
    if not xs: return ""
    return ('<p>Hours, fees and rules for specific sites: '+" · ".join(f'<a href="{p}">{e(STRIKING[p])}</a>' for f,p in xs)+"</p>")

# Dec 31 2026: "Most-searched sites" block on metro pages, linking top-10 facility pages with descriptive anchors.
MOST_SEARCHED={
 ("MI","Detroit"):[("/mi/detroit/detroit-dpw-j-fons-yard/","Detroit DPW J. Fons Yard: free bulk, yard waste and tire drop-off (6451 E. McNichols)")],
 ("TN","Nashville"):[("/tn/nashville/anderson-lane-convenience-center/","Anderson Lane Convenience Center hours, fees and drop-off (Madison)")],
 ("TX","Austin"):[("/tx/austin/hutto-recycling-center-williamson-county/","Hutto Recycling Center (Williamson County): hours, latex paint, used oil and fees"),
                  ("/tx/austin/travis-county-1431-citizens-collection-center/","Travis County 1431 Citizens Collection Center: hours and fees (household trash)")],
 ("AZ","Tucson"):[("/az/tucson/pima-county-ina-road-waste-tire-collection-facility/","Tucson tire disposal: Pima County Ina Road Waste Tire Collection Facility hours and fees")],
}

# Jan 1 2027: link Cleveland, Detroit and Jacksonville metro pages to their best-ranking
# facility pages recorded in saved Search Console data (December 2026), and back.
RANKED_LINKS={
 ("OH","Cleveland"):[
   ("/oh/cleveland/shaker-heights-public-works/","Shaker Heights Public Works: scrap tires, batteries and hazardous waste drop-off"),
   ("/oh/cleveland/lake-county-solid-waste-facility/","Lake County Solid Waste Facility in Painesville: e-waste, tires and Saturday hazardous waste"),
   ("/oh/cleveland/ret3-job-corp-electronics-drop-off/","RET3 Job Corp. electronics recycling drop-off in Cleveland")],
 ("MI","Detroit"):[
   ("/mi/detroit/detroit-dpw-j-fons-yard/","Detroit DPW J. Fons Yard: free bulk, yard waste and tire drop-off (6451 E. McNichols)"),
   ("/mi/detroit/detroit-dpw-southfield-yard/","Detroit DPW Southfield Yard: bulk, yard waste and tire drop-off (12255 Southfield Rd.)")],
 ("FL","Jacksonville"):[
   ("/fl/jacksonville/st-johns-county-tillman-ridge-transfer-station/","St. Johns County Tillman Ridge Transfer Station in Elkton: hazardous waste, electronics and tires"),
   ("/fl/jacksonville/clay-county-rosemary-hill-solid-waste-management-facility/","Clay County Rosemary Hill facility in Green Cove Springs: hazardous waste, electronics and tires")],
}
MOST_SEARCHED.update(RANKED_LINKS)

def ranked_facility_links(f,m):
    xs=RANKED_LINKS.get((m["st"],m["city"]))
    if not xs: return ""
    fp=fpath(f,m)
    paths={fpath(o,m) for o in m["facilities"]}
    sib=[(p,t) for p,t in xs if p!=fp and p in paths]
    return ('<section id="related-drop-offs"><h2>More '+e(m["city"])+' area drop-off guides</h2><p><a href="'+cpath(m)+'">Compare '+e(m["city"])+', '+e(m["st"])+' hazardous waste, recycling and disposal drop-off sites</a></p>'
            +("<ul>"+"".join(f'<li><a href="{p}">{e(t)}</a></li>' for p,t in sib)+"</ul>" if sib else "")+"</section>")

def most_searched_block(m):
    xs=MOST_SEARCHED.get((m["st"],m["city"]))
    if not xs: return ""
    paths={fpath(f,m) for f in m["facilities"]}
    xs=[(p,t) for p,t in xs if p in paths]
    if not xs: return ""
    intro=('Drop-off pages in the '+e(m["city"])+' area with the best recorded positions in Google results, with hours, fees and accepted materials from each official source.'
           if (m["st"],m["city"])==("OH","Cleveland") else
           'Drop-off pages in the '+e(m["city"])+' area that appear near the top of Google results, with hours, fees and accepted materials from each official source.')
    if (m["st"],m["city"])==("FL","Jacksonville"):
        intro='Jacksonville area drop-off pages that have appeared in Google results, with hours, fees and accepted materials from each official source.'
    return ('<section id="most-searched"><h2>Most-searched sites</h2><p>'+intro+'</p><ul>'
            +"".join(f'<li><a href="{p}">{e(t)}</a></li>' for p,t in xs)+"</ul></section>")

def sibling_striking_links(f,m):
    xs=_striking_in_city(m, exclude=fpath(f,m))
    featured={p for p,_ in RANKED_LINKS.get((m["st"],m["city"]),[])}
    xs=[(o,p) for o,p in xs if p not in featured]
    if not xs: return ""
    return (f'<p>Also in the {e(m["city"])} directory: '+" · ".join(f'<a href="{p}">{e(STRIKING[p])}</a>' for _,p in xs)+"</p>")

def material_striking_links(s):
    xs=[(f,m,p) for p,(f,m) in STRIKING_INDEX.items() if any(x[0]==s for x in mats(f))]
    if not xs: return ""
    xs.sort(key=lambda x:list(STRIKING).index(x[2]))
    return ('<p>Hours, fees and rules for specific sites: '+" · ".join(f'<a href="{p}">{e(STRIKING[p])}</a>' for f,m,p in xs)+"</p>")

def home_striking_links():
    lis=[]
    for p in STRIKING:
        f,m=STRIKING_INDEX[p]
        hrs=(f.get("hours") or "").strip()
        lis.append(f'<li><a href="{p}">{e(STRIKING[p])}</a> ({e(m["city"])}, {e(m["st"])})'+(f'<span class="meta"> · Hours: {e(hrs)}</span>' if hrs else "")+"</li>")
    return ("<h2>Drop-off guides: hours, fees and rules</h2><p>Facility pages with the address, hours, fees, accepted materials and eligibility rules for one drop-off site, each linked to its official source.</p><ul>"
            +"".join(lis)+"</ul>")
# ---------------------------------------------------------------------------

MAT_H1={"household-chemicals":"hazardous waste","tires":"tires","e-waste":"e-waste","paint":"paint","motor-oil":"motor oil","batteries":"batteries"}  # city H1 priority order
MAT_SHORT={"e-waste":"electronics","household-chemicals":"household chemicals","motor-oil":"motor oil","paint":"paint","tires":"tires","batteries":"batteries"}
ORG_ID=BASE+"/#organization"
DAY_ABBR=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
DAY_SCHEMA={"Mon":"Monday","Tue":"Tuesday","Wed":"Wednesday","Thu":"Thursday","Fri":"Friday","Sat":"Saturday","Sun":"Sunday"}
GENERIC_BIZ=("Can businesses use these drop-off sites?","Do not assume so. Many household hazardous-waste programs restrict drop-offs to residents and exclude commercial waste. Read the eligibility notes for the individual facility, then confirm with the linked government or operator source. A place listed near your business may still require a commercial disposal service or a separate appointment.")
GENERIC_HOURS=("Are the hours and fees guaranteed?","No. TossMap shows source links and last-checked dates so you can see where a listing came from and when it was reviewed. Hours, fees and accepted materials can change after that check. Confirm with the linked facility or government page before loading your vehicle and making the trip.")
GENERIC_PAINT=("Where can I drop off old paint?","Start with your city's paint listings and read the linked operator's rules. Accepted paint types, container limits, residency requirements and fees vary by location. Confirm the current hours and whether an appointment is needed before driving. Do not assume a site that takes oil-based paint also takes latex paint.")

def is_event(f):
    h=f.get("hours") or ""
    if re.search(r"Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Nov|Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct)\s+(\d{1,2}),\s*(20\d{2})", h):
        return True
    return bool(re.match(r"Collection days:", h, re.I))

# A one-day event whose own date is before today's build date has passed: no Event markup, and pages say so plainly.
_EVMON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def event_day(f):
    mm=re.search(r"Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2}),\s*(20\d{2})", f.get("hours") or "")
    return f"{int(mm.group(3)):04d}-{_EVMON.index(mm.group(1))+1:02d}-{int(mm.group(2)):02d}" if mm else None
def is_past_event(f):
    d=event_day(f)
    return bool(d and d<TODAY)
def past_event_note(f):
    if not is_past_event(f): return ""
    d=datetime.date.fromisoformat(event_day(f)).strftime("%B %-d, %Y")
    return f"This collection event ({d}) has already taken place. It is kept here for reference; check the official source for the next date before you go."

def parse_address(addr):
    core=addr.strip(); parent=None
    pm=re.match(r"^(.*?)(\s*\([^)]+\))\s*$", core)
    if pm and re.search(r"[A-Z]{2}(?:\s+\d{5})?\s*$", pm.group(1)):
        core=pm.group(1).strip(); parent=pm.group(2).strip()
    m=re.match(r"^(?P<street>.+),\s*(?P<locality>[^,]+),\s*(?P<region>[A-Z]{2})(?:\s+(?P<postal>\d{5}(?:-\d{4})?))?$", core)
    if m:
        street=m.group("street").strip()
        if parent: street=f"{street} {parent}"
        pa={"@type":"PostalAddress","streetAddress":street,"addressLocality":m.group("locality").strip(),"addressRegion":m.group("region"),"addressCountry":"US"}
        if m.group("postal"): pa["postalCode"]=m.group("postal")
        return pa
    pa={"@type":"PostalAddress","streetAddress":addr,"addressCountry":"US"}
    m2=re.search(r",\s*([A-Z]{2})(?:\s+(\d{5}(?:-\d{4})?))?\s*$", core)
    if m2:
        pa["addressRegion"]=m2.group(1)
        if m2.group(2): pa["postalCode"]=m2.group(2)
    return pa

def parse_time(tok, inherit=None):
    t=tok.strip().lower().replace(" ","")
    if t in ("noon","12pm"): return "12:00"
    if t in ("midnight","12am"): return "00:00"
    m=re.match(r"^(\d{1,2})(?::(\d{2}))?(am|pm)?$", t)
    if not m: return None
    ap=m.group(3) or inherit
    if not ap: return None
    hh=int(m.group(1)); mm=int(m.group(2) or 0)
    if hh==12: hh=0 if ap=="am" else 12
    elif ap=="pm": hh+=12
    if not (0<=hh<=23 and 0<=mm<=59): return None
    return f"{hh:02d}:{mm:02d}"

def parse_days(tok):
    tok=tok.strip().replace("–","-").replace("—","-")
    low=tok.lower()
    if low=="daily": return list(DAY_ABBR)
    week={
        "monday":"Mon","mondays":"Mon","tuesday":"Tue","tuesdays":"Tue","wednesday":"Wed","wednesdays":"Wed",
        "thursday":"Thu","thursdays":"Thu","friday":"Fri","fridays":"Fri","saturday":"Sat","saturdays":"Sat",
        "sunday":"Sun","sundays":"Sun"
    }
    if tok in DAY_ABBR: return [tok]
    if low in week: return [week[low]]
    m=re.match(r"^([A-Z][a-z]{2})-([A-Z][a-z]{2})$", tok)
    if m and m.group(1) in DAY_ABBR and m.group(2) in DAY_ABBR:
        a,b=DAY_ABBR.index(m.group(1)), DAY_ABBR.index(m.group(2))
        if a<=b: return DAY_ABBR[a:b+1]
        return DAY_ABBR[a:]+DAY_ABBR[:b+1]
    parts=[p.strip() for p in tok.split(",")]
    if parts and all(p in DAY_ABBR for p in parts):
        return parts
    return None

def opening_hours_spec(hours):
    if not hours or is_event({"hours":hours}):
        return None
    h=hours.strip()
    if re.search(r"\b(1st|2nd|3rd|4th|first|second|third|fourth|appointment|scheduled|select|seasonal|next:|hours not published)\b", h, re.I):
        return None
    h=re.sub(r"\s*\([^)]*closed[^)]*\)","",h,flags=re.I)
    h=re.sub(r";\s*closed\b.*$","",h,flags=re.I)
    h=h.strip().rstrip(";").strip()
    if not h: return None
    specs=[]
    for seg in re.split(r";\s*", h):
        seg=seg.strip()
        if not seg: continue
        m=re.match(r"^(.+?)\s+(\d{1,2}(?::\d{2})?\s*(?:am|pm)?|noon)\s*[–-]\s*(\d{1,2}(?::\d{2})?\s*(?:am|pm)|noon)$", seg, re.I)
        if not m: return None
        days=parse_days(m.group(1))
        close_ap=re.search(r"(am|pm)$", m.group(3).strip().lower().replace(" ",""))
        inherit=close_ap.group(1) if close_ap else None
        op,cl=parse_time(m.group(2), inherit), parse_time(m.group(3))
        if not days or not op or not cl: return None
        for d in days:
            specs.append({"@type":"OpeningHoursSpecification","dayOfWeek":"https://schema.org/"+DAY_SCHEMA[d],"opens":op,"closes":cl})
    return specs or None

def drop_empty(o):
    if isinstance(o, dict):
        return {k:drop_empty(v) for k,v in o.items() if v is not None and v!="" and v!=[] and v!={}}
    if isinstance(o, list):
        return [drop_empty(x) for x in o]
    return o

def appointment_status(f):
    hours=(f.get("hours") or ""); notes=(f.get("notes") or ""); t=(hours+" "+notes).lower()
    if re.search(r"\bno appointment\b", t) and not re.search(r"\bby appointment\b|\bappointment required\b|\bappointment only\b|\bappointment \+", t):
        return "no"
    if re.search(r"\bappointment required\b|\bappointment only\b|\bappointment \+", t):
        return "yes"
    if re.match(r"by appointment\b", hours.strip(), re.I):
        return "yes"
    if re.search(r",\s*by appointment\s*$", hours, re.I):
        return "yes"
    if re.search(r"\bby appointment\b", t):
        return "sometimes"
    return "no"

def checked_phrase(fs):
    dates=sorted({f["checked"] for f in fs if f.get("checked")})
    if not dates: return ""
    if dates[0]==dates[-1]: return f"Last checked {dates[0]}."
    return f"Last checked {dates[0]} to {dates[-1]}."

def field_or_check(val):
    v=(val or "").strip()
    return v if v else "check source"

def format_updated(iso):
    return datetime.date.fromisoformat(iso).strftime("%B %-d, %Y")

def checked_month_label(fs):
    dates=sorted({f["checked"] for f in fs if f.get("checked")})
    if not dates: return ""
    months=sorted({datetime.date.fromisoformat(d).strftime("%b %Y") for d in dates})
    if len(months)==1:
        return f"Checked {months[0]}"
    a=datetime.date.fromisoformat(dates[0]); b=datetime.date.fromisoformat(dates[-1])
    if a.year==b.year:
        return f"Checked {a.strftime('%b %-d')}–{b.strftime('%b %-d, %Y')}"
    return f"Checked {a.strftime('%b %-d, %Y')}–{b.strftime('%b %-d, %Y')}"

def freshness_plain(fs):
    dates=[f["checked"] for f in fs if f.get("checked")]
    if not dates: return ""
    text=f"Updated {format_updated(max(dates))}."
    label=checked_month_label(fs)
    if label: text+=f" {label}."
    text+=" Confirm with the official source before you go."
    return text

def freshness_html(fs):
    text=freshness_plain(fs)
    return f'<p class="meta freshness">{e(text)}</p>' if text else ""

def unique_sources(fs):
    seen=[]
    for f in fs:
        u=f.get("source")
        if u and u not in seen: seen.append(u)
    return seen

def source_html(fs):
    seen=unique_sources(fs)
    if not seen: return ""
    label="Source" if len(seen)==1 else "Sources"
    return label+": "+"; ".join(f'<a href="{e(u)}" rel="nofollow noopener">{e(u)}</a>' for u in seen)+"."

def source_plain(fs):
    seen=unique_sources(fs)
    if not seen: return ""
    label="Source" if len(seen)==1 else "Sources"
    return label+": "+"; ".join(seen)+"."

def group_facilities(fs):
    groups=[]
    for f in fs:
        key=(f["accepts"],f["hours"],f.get("notes") or "",f.get("fees") or "",f["source"])
        for g in groups:
            if g["key"]==key:
                g["items"].append(f); break
        else:
            groups.append({"key":key,"items":[f]})
    return groups

def names_phrase(fs, html=False):
    names=[f["name"] for f in fs]
    if len(fs)>1:
        for sep in (" – ", " — ", " - "):
            if all(sep in n for n in names):
                prefs=[n.rsplit(sep,1)[0] for n in names]
                sufs=[n.rsplit(sep,1)[1] for n in names]
                if len(set(prefs))==1:
                    if html:
                        bits=[f'<a href="{f.get("_fp") or "#"+slug(f["name"])}">{e(s)}</a>' for f,s in zip(fs,sufs)]
                    else:
                        bits=list(sufs)
                    mid=f"{bits[0]} and {bits[1]}" if len(bits)==2 else (", ".join(bits[:-1])+", and "+bits[-1])
                    pref=e(prefs[0]) if html else prefs[0]
                    return f"{len(fs)} {pref} sites ({mid})"
    if html:
        bits=[f'<a href="{f.get("_fp") or "#"+slug(f["name"])}">{e(f["name"])}</a>' for f in fs]
    else:
        bits=list(names)
    if len(bits)==1: return bits[0]
    if len(bits)==2: return f"{bits[0]} and {bits[1]}"
    return ", ".join(bits[:-1])+", and "+bits[-1]

def join_sents(*parts):
    text=" ".join(p.strip() for p in parts if p and p.strip())
    text=re.sub(r"\s+\.", ".", text)
    text=re.sub(r"\.{2,}", ".", text)
    text=re.sub(r" \s+", " ", text)
    return text.strip()

def city_overview_qa(m):
    city,st,fs=m["city"],m["st"],m["facilities"]
    note=(m.get("note") or "").strip()
    q=f"Where can I drop off hazardous waste in {city}?"
    named=next((f for f in fs if f["name"]==CITY_NAMED.get((st,city))),None)
    if named: q=f"Where can I drop off hazardous waste in {city} (Under the Sink)?" if named["name"]=="Under The Sink" else f"Where can I drop off hazardous waste in {city} ({named['name']})?"
    if not fs:
        parts=[f"TossMap does not list a permanent drop-off site in {city}, {st}."]
        if note: parts.append(note)
        parts.append("Confirm any current options on the official source before you go.")
        plain=join_sents(*parts)
        return q, e(plain), plain
    events=[f for f in fs if is_event(f)]
    standing=[f for f in fs if not is_event(f)]
    have=[n.split(" (")[0].lower() for s,n,_ in MAT if any(x[0]==s for f in fs for x in mats(f))]
    if len(have)>1: mat_list=", ".join(have[:-1])+" and "+have[-1]
    elif have: mat_list=have[0]
    else: mat_list="the materials named in the listings"
    parts=[]
    if named: parts.append(f'{city}\'s household hazardous waste drop-off is {named["name"]} at {named["address"]}. Hours recorded: {named["hours"]}.')
    if standing and not events:
        n=len(standing)
        parts.append(f"TossMap lists {n} official drop-off site{'s' if n!=1 else ''} in {city}, {st}.")
        parts.append(f"Listed materials include {mat_list}.")
    elif events and not standing:
        parts.append(f"TossMap does not list a permanent drop-off site in {city}, {st}.")
        for f in events:
            parts.append(f'The official source lists {f["name"]} at {f["address"]}. Hours recorded: {f["hours"]}.'+(" That date has passed; check the source for the next one." if is_past_event(f) else ""))
        parts.append("This is a scheduled collection event, not a year-round drop-off site.")
    else:
        parts.append(f"TossMap lists {len(standing)} official standing drop-off site{'s' if len(standing)!=1 else ''} and {len(events)} scheduled collection event{'s' if len(events)!=1 else ''} in {city}, {st}.")
        parts.append(f"Listed materials include {mat_list}.")
    if note: parts.append(note)
    notes=[(f.get("notes") or "").strip() for f in fs]
    if all(notes) and len(set(notes))==1:
        parts.append(notes[0].rstrip(".")+".")
    else:
        stts=[appointment_status(f) for f in fs]
        if stts and all(s=="yes" for s in stts):
            parts.append("Listings record that an appointment is required.")
        elif any(s in ("yes","sometimes") for s in stts):
            parts.append("Some listings require an appointment; see each listing.")
    parts.append(checked_phrase(fs))
    parts.append("Confirm current hours, eligibility and acceptance with the official source before you go.")
    plain=join_sents(*parts)
    return q, e(plain)+" "+source_html(fs), plain+" "+source_plain(fs)

def material_qa(m, s, fs, html=True):
    if not fs: return None
    city,st=m["city"],m["st"]
    low=MAT_SHORT[s]
    q=f"Where can I drop off {low} in {city}?"
    events=[f for f in fs if is_event(f)]
    standing=[f for f in fs if not is_event(f)]
    groups=group_facilities(fs)
    shared_notes=None
    note_set={(g["items"][0].get("notes") or "").strip() for g in groups}
    if len(note_set)==1: shared_notes=note_set.pop() or None
    def group_sentence(g, as_html):
        items=g["items"]; f=items[0]
        who=names_phrase(items, html=as_html)
        if len(items)==1:
            sent=f"{who} at {e(f['address']) if as_html else f['address']} is listed as accepting {low}."
        else:
            sent=f"{who} are listed as accepting {low}."
        acc=f["accepts"]
        if re.search(r"\bno |\bnot |\blimit|\d+\s*(gal|qt|lb|tires?)\b|\boil-based|\blatex", acc, re.I):
            sent+=f" The listing records acceptance as: {e(acc) if as_html else acc}."
        if is_event(f):
            hrs=e(f["hours"]) if as_html else f["hours"]
            sent+=f" Recorded hours: {hrs}. This is a scheduled event, not a permanent drop-off site."+(" That date has passed; check the source for the next one." if is_past_event(f) else "")
        stt=appointment_status(f)
        notes_already=(f.get("notes") or "")
        if stt=="yes" and "appoint" not in notes_already.lower():
            sent+=" The listing records that an appointment is required."
        if stt=="sometimes" and "appoint" not in notes_already.lower():
            sent+=" The listing records that some visits require an appointment."
        if not shared_notes and notes_already.strip():
            sent+=" "+(e(notes_already) if as_html else notes_already).rstrip(".")+"."
        return sent
    def build(as_html):
        ps=[]
        if events and not standing:
            ps.append(f"TossMap does not list a permanent drop-off for {low} in {city}, {st}.")
        for g in groups:
            ps.append(group_sentence(g, as_html))
        if shared_notes:
            ps.append((e(shared_notes) if as_html else shared_notes).rstrip(".")+".")
        ps.append(checked_phrase(fs))
        ps.append("Confirm current acceptance, hours and eligibility with the official source before you go.")
        body=join_sents(*ps)
        return body+" "+(source_html(fs) if as_html else source_plain(fs))
    return q, build(True), build(False)

def event_vs_permanent_qa(m):
    fs=m["facilities"]
    events=[f for f in fs if is_event(f)]
    standing=[f for f in fs if not is_event(f)]
    if not events: return None
    q="Household collection event or permanent drop-off?"
    if events and not standing:
        plain=join_sents(
            f"In {m['city']}, the listed option is a scheduled collection event, not a permanent drop-off site.",
            "Event dates expire, and hours or acceptance can change. Confirm the current schedule on the official source before you go.",
            checked_phrase(events))
        return q, e(plain)+" "+source_html(events), plain+" "+source_plain(events)
    def body(as_html):
        stn=names_phrase(standing, html=as_html)
        ev=names_phrase(events, html=as_html)
        site="a standing drop-off site" if len(standing)==1 else "standing drop-off sites"
        evw="a scheduled collection event" if len(events)==1 else "scheduled collection events"
        vs,ve=("is","is") if (len(standing)==1,len(events)==1)==(True,True) else (("is" if len(standing)==1 else "are"), ("is" if len(events)==1 else "are"))
        return join_sents(
            f"In {m['city']}, {stn} {vs} listed as {site}, and {ev} {ve} listed as {evw}.",
            "Do not treat an event date as year-round hours. Confirm both options on the official source before you go.",
            checked_phrase(fs),
            source_html(fs) if as_html else source_plain(fs))
    return q, body(True), body(False)

def generic_material_faq(s):
    if s=="paint": return GENERIC_PAINT
    low=MAT_SHORT[s]
    q=f"Where can I drop off {low}?"
    a=(f"Start with your city's {low} listings and read the linked operator's rules. "
       "Limits, residency requirements and fees vary by location. "
       "Confirm the current hours and whether an appointment is needed before driving.")
    return q,a

def faq_block(qas):
    if not qas: return "", None
    parts=[]
    for q,h,_ in qas:
        wrap="div" if re.search(r"<(ul|ol|table|section|div)\b", h) else "p"
        parts.append(f"<h2>{e(q)}</h2><{wrap}>{h}</{wrap}>")
    html_out='<section class="answers">'+"".join(parts)+"</section>"
    faq={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":p}} for q,_,p in qas]}
    return html_out, faq

def city_hours_fees_qa(m):
    fs=m["facilities"]
    if not fs: return None
    q=f"What hours, fees and accepted items are listed in {m['city']}?"
    intro="These hours, fees and accepted items come from each listing's official source. "+freshness_plain(fs)
    def item_plain(f):
        return (f'{f["name"]}: hours {field_or_check(f.get("hours"))}; '
                f'fees {field_or_check(f.get("fees"))}; '
                f'accepts {field_or_check(f.get("accepts"))}.')
    items="".join(
        f'<li><a href="{fpath(f,m)}">{e(item_plain(f))}</a></li>'
        for f in fs)
    html=e(intro)+f'<ul class="facts">{items}</ul>'
    plain=intro+" "+" ".join(item_plain(f) for f in fs)
    return q, html, plain

def facility_place(f, m):
    place={"@type":"Place","@id":f"{BASE}{cpath(m)}#{slug(f['name'])}","name":f["name"],
           "address":parse_address(f["address"]),"description":"Accepts: "+f["accepts"],"url":BASE+fpath(f,m),"sameAs":f["source"]}
    props=[{"@type":"PropertyValue","name":"Accepted materials","value":f["accepts"]}]
    if f.get("checked"): props.append({"@type":"PropertyValue","name":"Last checked","value":f["checked"]})
    if (f.get("notes") or "").strip(): props.append({"@type":"PropertyValue","name":"Eligibility notes","value":f["notes"]})
    if f.get("fees"): props.append({"@type":"PropertyValue","name":"Fees","value":f["fees"]})
    if f.get("operator") and f["operator"]!=UNKNOWN:
        props.append({"@type":"PropertyValue","name":"Operator","value":f["operator"]})
    if (f.get("source_notice") or "").strip():
        props.append({"@type":"PropertyValue","name":"Source notice","value":f["source_notice"]})
    place["additionalProperty"]=props
    # Telephone only when the source-backed notes contain exactly one distinct US phone number (already visible on the page).
    phones={re.sub(r"\D","",x) for x in re.findall(r"\(?\b\d{3}\)?[ .-]\d{3}-\d{4}\b",f.get("notes") or "")}
    if len(phones)==1:
        d=phones.pop(); place["telephone"]=f"+1-{d[:3]}-{d[3:6]}-{d[6:]}"
    # Free-entry flag only when the reviewed fee answer is an evidence-backed "no" (never inferred from blank or conditional fees).
    fee=(f.get("questions") or {}).get("fee_charged") or {}
    if fee.get("answer")=="no" and fee.get("evidence"): place["isAccessibleForFree"]=True
    spec=opening_hours_spec(f["hours"])
    if spec: place["openingHoursSpecification"]=spec
    elif f.get("hours"):
        place["description"]=place["description"]+". Hours: "+f["hours"]
    return drop_empty(place)

def city_qas(m, have):
    qas=[city_overview_qa(m)]
    hf=city_hours_fees_qa(m)
    if hf: qas.append(hf)
    for s,n in have:
        fs=[f for f in m["facilities"] if any(x[0]==s for x in mats(f))]
        qa=material_qa(m,s,fs)
        if qa: qas.append(qa)
    ev=event_vs_permanent_qa(m)
    if ev: qas.append(ev)
    if m["facilities"]:
        qas.append((GENERIC_HOURS[0], e(GENERIC_HOURS[1]), GENERIC_HOURS[1]))
        qas.append((GENERIC_BIZ[0], e(GENERIC_BIZ[1]), GENERIC_BIZ[1]))
    return qas

def material_seo(s, n, nsites, nmetros):
    """Title, H1 and meta description for a material hub. Counts come from facilities.json at build time."""
    low=n.split(" (")[0].lower()
    title=f"Where to recycle or dispose of {low}: {nsites} drop-off sites by city | TossMap"
    h1=f"Where to drop off {low} near you"
    desc=f"{plural(nsites,'official '+low+' drop-off location')} in {nmetros} US metro areas, with addresses, hours, limits and source links."
    if s=="tires":
        title=f"Tire disposal near me: {nsites} official drop-off sites | TossMap"
        h1="Tire disposal near you: official drop-off sites by city"
        desc=f"Tire disposal near you: {nsites} official drop-off sites in {nmetros} US metros, with addresses, hours, tire limits, fees and a source link for every listing."
    elif s=="e-waste":
        title=f"E-waste recycling near me: {nsites} official drop-off sites | TossMap"
        h1="Electronics (e-waste) recycling near you: official drop-off sites by city"
        desc=f"Electronics and e-waste recycling near you: {nsites} official drop-off sites in {nmetros} US metros, with accepted items, hours, fees and a source link for every listing."
    elif s=="batteries":
        title=f"Battery disposal & recycling near me: {nsites} sites | TossMap"
        h1="Battery recycling and disposal near you"
        # Battery types differ by site (some take only vehicle/lead-acid batteries); each listing states what it takes.
        desc=f"Battery disposal near you: {nsites} official drop-off sites in {nmetros} US metros, from Portland to NYC. Battery types each site takes, hours and source links."
    elif s=="household-chemicals":
        title=f"Household hazardous waste disposal near me: {nsites} sites | TossMap"
        h1="Household hazardous waste disposal near you"
        # Do not claim every listing takes cleaners and pesticides; those appear on some, not all, household-chemicals sites.
        desc=f"Household hazardous waste (HHW) disposal near you: {nsites} official drop-off sites in {nmetros} US metros, with hours, limits and source links."
    elif s=="paint":
        title=f"Paint disposal near me: {nsites} official drop-off sites | TossMap"
        h1="Paint disposal near you: where to drop off old paint"
        # Many sites take only oil-based paint (no latex); each listing states which.
        desc=f"Where to dispose of paint near you: {nsites} official drop-off sites in {nmetros} US metros. Some take only oil-based paint; each listing says what it accepts."
    elif s=="motor-oil":
        title=f"Motor oil disposal near me: {nsites} official drop-off sites | TossMap"  # Dec 18 2026: dropped "Used" to keep the title within 65 chars
        h1="Used motor oil recycling and disposal near you"
        desc=f"Used motor oil recycling near you: {nsites} official drop-off sites in {nmetros} US metros, with quantity limits, hours, fees and a source link for every listing."
    return title,h1,desc

def material_page_qas(s, n, nsites, nmetros):
    low=n.split(" (")[0].lower()
    lead_q={"tires":"Where is tire disposal near me?","e-waste":"Where can I recycle electronics near me?","batteries":"Where can I recycle batteries near me?","paint":"Where can I dispose of paint near me?","motor-oil":"Where can I recycle used motor oil near me?","household-chemicals":"Where can I dispose of household hazardous waste near me?"}.get(s,f"Where can I drop off {low} near you?")
    lead=(f"TossMap lists {nsites} official drop-off site{'s' if nsites!=1 else ''} in {nmetros} US metro area{'s' if nmetros!=1 else ''} that list {low} as accepted. "
          "Rules, limits and residency requirements vary. Each city section below links to the listing and its official source, with a last-checked date. "
          "Confirm with that source before you go.")
    gq,ga=generic_material_faq(s)
    qas=[(lead_q, e(lead), lead)]
    if gq!=lead_q:
        qas.append((gq, e(ga), ga))
    qas.append((GENERIC_BIZ[0], e(GENERIC_BIZ[1]), GENERIC_BIZ[1]))
    qas.append((GENERIC_HOURS[0], e(GENERIC_HOURS[1]), GENERIC_HOURS[1]))
    return qas

def write_llms(matidx):
    n=sum(len(m["facilities"]) for m in D)
    nstates=len(states)
    lines=["# TossMap","",
           f"> Every TossMap listing is verified against an official government or facility-operator source. Each of the {n} sites includes that source link and a last-checked date. The data is unique because it is a source-backed, dated record — not an unverified aggregate. TossMap does not operate the listed facilities.","",
           f"TossMap lists {n} drop-off sites across {len(D)} US metro areas in {nstates} states. Listings include accepted materials, addresses, hours, fees and eligibility notes when the official source provides them. Rules and hours can change. Confirm with the linked operator before driving; a listing does not guarantee acceptance, availability or free service. Do not treat household waste listings as permission to bring commercial waste.","",
           f"A complete plain-text dump of every listing is in [llms-full.txt]({BASE}/llms-full.txt).",
           "API for agents: https://api.tossmap.com/llms.txt — paid per call in USDC via x402; free coverage checks and 3 free searches/day. After that, searches cost $0.01, facility records $0.005, and the full dataset snapshot $2. A one-city snapshot costs $0.25 at GET https://api.tossmap.com/v1/snapshot/{metro} and returns every listing for one metro. Metro slugs are listed at https://api.tossmap.com/v1/coverage.",
           "MCP server for agents: https://api.tossmap.com/mcp (Streamable HTTP; tools: search_facilities, get_facility, coverage).","",
           "## Find a drop-off",
           f"- [Cities and materials]({BASE}/): directory index"]
    for s,nm,_ in MAT:
        ms=matidx[s]
        nsites=sum(len([f for f in m["facilities"] if any(x[0]==s for x in mats(f))]) for m in ms)
        lines.append(f"- [{nm}]({BASE}/{s}/): {nsites} official listings in {len(ms)} metro areas")
    lines += ["","## Cities"]
    for m in sorted(D, key=lambda x:x["city"]):
        lines.append(f"- [{m['city']}, {m['st']}]({BASE}{cpath(m)})")
    lines += ["", "## Facilities"]
    for m in sorted(D,key=lambda x:(x["city"],x["st"])):
        for f in m["facilities"]:
            lines.append(f"- [{f['name']} — {m['city']}, {m['st']}]({BASE}{fpath(f,m)})")
    lines += ["","## Optional",f"- [Dataset]({BASE}/data/): coverage, a free sample, and how agents can buy access",f"- [License]({BASE}/data/license/): TossMap Data License v1.0",f"- [Privacy]({BASE}/privacy.html)",f"- [Newsletter]({BASE}/newsletter/): local drop-off updates",f"- [Full listings (plain text)]({BASE}/llms-full.txt)",""]
    open(f"{OUT}/llms.txt","w").write("\n".join(lines))

def write_llms_full():
    n=sum(len(m["facilities"]) for m in D)
    nstates=len(states)
    lines=["# TossMap — full facility listings","",
           f"Every listing below is verified against an official government or facility-operator source and includes that source URL and a last-checked date. TossMap lists {n} drop-off sites across {len(D)} US metro areas in {nstates} states. TossMap does not operate these facilities. Rules and hours can change; confirm with the official source before driving.","",
           f"A shorter index is in {BASE}/llms.txt.","",]
    by_state={}
    for m in D:
        by_state.setdefault((m["state"],m["st"]),[]).append(m)
    for (state,st),metros in sorted(by_state.items(), key=lambda x:x[0][0]):
        lines.append(f"## {state}")
        lines.append("")
        for m in sorted(metros, key=lambda x:x["city"]):
            lines.append(f"### {m['city']}, {st}")
            lines.append("")
            for f in m["facilities"]:
                fees=(f.get("fees") or "").strip() or "not listed"
                lines += [
                    f"Name: {f['name']}",
                    f"City/state: {m['city']}, {st}",
                    f"Address: {f['address']}",
                    f"Materials accepted: {f['accepts']}",
                    f"Hours: {f['hours']}",
                    f"Fees: {fees}",
                    f"Official source: {f['source']}",
                    f"Last checked: {f['checked']}",
                    f"TossMap page: {BASE}{fpath(f,m)}",
                    "",
                ]
    open(f"{OUT}/llms-full.txt","w").write("\n".join(lines))

AI_BOTS=("GPTBot","ChatGPT-User","OAI-SearchBot","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Google-Extended")

def write_robots():
    lines=["# robots.txt — tossmap.com.",
           "# Every group repeats Allow because robots groups do not inherit.",
           "# AI answer-engines are welcome: listings are first-party, source-backed drop-off data.",
           "","User-agent: *","Allow: /","",
           "# AI answer-engines are explicitly welcome."]
    for bot in AI_BOTS:
        lines += [f"User-agent: {bot}","Allow: /",""]
    lines += [f"Sitemap: {BASE}/sitemap.xml",""]
    open(f"{OUT}/robots.txt","w").write("\n".join(lines))

def load_indexnow_key():
    for path in ("/workspace/tossmap/indexnow-key.txt","data/indexnow-key.txt"):
        if os.path.isfile(path):
            key=open(path).read().strip()
            if re.fullmatch(r"[A-Fa-f0-9]{32}", key):
                return key
    raise SystemExit("IndexNow key file missing; expected data/indexnow-key.txt")

def write_indexnow_key():
    key=load_indexnow_key()
    open(f"{OUT}/{key}.txt","w").write(key+"\n")
    try:
        os.makedirs("/workspace/tossmap", exist_ok=True)
        dest="/workspace/tossmap/indexnow-key.txt"
        if not os.path.isfile(dest) or open(dest).read().strip()!=key:
            open(dest,"w").write(key+"\n")
    except OSError:
        pass

def ldj(f, m):
    place=facility_place(f, m)
    hm=re.search(r"Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Nov|Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct)\s+(\d{1,2}),\s*(20\d{2})", f.get("hours",""))
    if hm:
        mon={"Jan":"01","Feb":"02","Mar":"03","Apr":"04","May":"05","Jun":"06","Jul":"07","Aug":"08","Sep":"09","Oct":"10","Nov":"11","Dec":"12"}[hm.group(1)]
        return drop_empty({"@type":"Event","name":f["name"],"startDate":f"{hm.group(3)}-{mon}-{int(hm.group(2)):02d}",
            "eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","eventStatus":"https://schema.org/EventScheduled",
            "location":place,"description":"Accepts: "+f["accepts"],"url":f["source"],
            "organizer":{"@type":"Organization","name":"Official source","url":f["source"]}})
    return place

def fac(f,m):
    tags=" ".join(f'<a href="/{s}/">{e(n)}</a>' for s,n,_ in mats(f))
    return f"""<div class="card" id="{slug(f['name'])}"><h3><a href="{fpath(f,m)}">{e(f['name'])}</a></h3><div>{e(f['address'])}</div>
<p><b>Accepts:</b> {e(f['accepts'])}<br><b>Hours:</b> {e(f['hours'])}{'<br><b>Fees:</b> '+e(f['fees']) if f['fees'] else ''}{'<br><b>Notes:</b> '+e(f['notes']) if f['notes'] else ''}</p>
{'<p class="note">'+e(f['source_notice'])+'</p>' if f.get('source_notice') else ''}{'<p class="note"><strong>Past event:</strong> '+e(past_event_note(f))+'</p>' if is_past_event(f) else ''}{'<p class="tags">'+tags+'</p>' if tags else ''}<div class="meta">Source: <a href="{e(f['source'])}" rel="nofollow noopener">{e(f['source'])}</a> · Last checked {f['checked']}</div></div>"""

CITY_ALIASES={
    "New York":("nyc","new york city"),
    "San Francisco":("sf",),
    "Los Angeles":("la county","l.a.","los angeles county"),
    "Washington":("d.c.","district of columbia","washington, dc"),
    "Honolulu":("oahu","city and county of honolulu"),
}
def residency_ok_for_city(f,m):
    """True when it is safe to say '{city} residents can drop off...'. Skip that claim if the listing limits use to a different place."""
    blob=" ".join((
        f.get("notes") or "",
        ((f.get("questions") or {}).get("residents_only") or {}).get("evidence") or "",
        f.get("fees") or "",
    )).lower()
    names=[m["city"].lower(), *CITY_ALIASES.get(m["city"],())]
    # "Fairfax County residents" / "county residents" — do not attribute that access to the metro city.
    for phrase in re.findall(r"((?:[a-z]+ ){0,3}(?:county|parish|city) residents|[a-z]+ residents)", blob):
        if not any(n and n in phrase for n in names):
            return False
    ro=((f.get("questions") or {}).get("residents_only") or {}).get("answer")
    if ro!="yes":
        return True
    if any(n and n in blob for n in names+[m["st"].lower(), (m.get("state") or "").lower()]):
        return True
    if not re.search(r"resident|county|city of|only", blob):
        return True
    return False

def facility_place_label(f,m):
    """City and state from the listing address, not the metro directory city."""
    pa=parse_address(f.get("address") or "")
    loc=(pa.get("addressLocality") or "").strip()
    region=(pa.get("addressRegion") or "").strip() or m["st"]
    if loc:
        return f"{loc}, {region}"
    mm=re.search(r",\s*([^,]+),\s*([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?\s*$", (f.get("address") or "").strip())
    if mm:
        return f"{mm.group(1).strip()}, {mm.group(2)}"
    return f"{m['city']}, {m['st']}"

def hours_is_short(hours):
    """True when hours are a short, single-line phrase (no sentence breaks)."""
    h=(hours or "").strip().rstrip(" .")
    if not h or len(h)>70:
        return False
    tmp=re.sub(r"(?i)\b[ap]\.m\.","",h)
    return not re.search(r"\.", tmp)

def fee_clause(fees):
    """Attach only a short fee phrase. Omit long or multi-clause fee prose; never invent a value."""
    raw=(fees or "").strip()
    if not raw:
        return ""
    text=raw.rstrip(" .")
    if re.fullmatch(r"free", text, re.I):
        return ", and it's free"
    m=re.match(r"(?i)^free(\s+(?:for|with)\s+.{1,40})$", text)
    if m and not re.search(r"[;.$]", text) and len(text)<=60:
        return f", and it's free{m.group(1)}"
    tmp=re.sub(r"(?i)\b[ap]\.m\.","",text)
    if len(text)<=60 and not re.search(r"[;.]", tmp):
        return f"; fees: {text}"
    return ""

def source_domain(url):
    host=urlparse(url).netloc.lower()
    if host.startswith("www."):
        host=host[4:]
    return host

def source_sentence(url):
    url=(url or "").strip()
    if not url:
        return ""
    label=source_domain(url) or url
    return f' Source: <a href="{e(url)}" rel="noopener">{e(label)}</a>.'

def _lead_word_count(sentence, url):
    vis=sentence
    if url:
        vis+=f" Source: {source_domain(url) or url}."
    return len(vis.split())

def _sentence_with_hours_fees(lead, hours_core, fee):
    if hours_core=="see":
        return lead+fee+". See hours below." if fee else lead+". See hours below."
    if hours_core:
        return lead+f", {hours_core}"+fee+"."
    return lead+fee+"."

def attach_hours_fees(lead, hours, fees, source_url=""):
    """Add short hours/fees only. Long hours become 'See hours below.'; long fees are omitted. Keep the line to about 35 words."""
    hours_core=(hours or "").strip().rstrip(" .")
    fee=fee_clause(fees)
    candidates=[]
    if hours_core and hours_is_short(hours_core):
        candidates.append(_sentence_with_hours_fees(lead, hours_core, fee))
        if fee:
            candidates.append(_sentence_with_hours_fees(lead, hours_core, ""))
    if hours_core:
        candidates.append(_sentence_with_hours_fees(lead, "see", fee))
        candidates.append(_sentence_with_hours_fees(lead, "see", ""))
    else:
        candidates.append(_sentence_with_hours_fees(lead, "", fee))
        candidates.append(lead+".")
    for sentence in candidates:
        if _lead_word_count(sentence, source_url)<=35:
            return sentence
    return lead+"."

def facility_direct_answer(f,m):
    """One short sentence from verified fields only. Skip unknown fields rather than invent them."""
    materials=[MAT_SHORT[s] for s,_,_ in mats(f)]
    place=facility_place_label(f,m)
    if materials:
        if residency_ok_for_city(f,m) and f["name"]!="Berea Service Garage (computers, tires & HHW)":
            lead=f"{m['city']} residents can drop off {and_list(materials)} at {f['name']}"
        else:
            lead=f"{f['name']} in {place} accepts {and_list(materials)}"
    else:
        lead=f"{f['name']} is a listed drop-off site in {place}"
    src=f.get("source") or ""
    html_lead=e(attach_hours_fees(lead, f.get("hours") or "", f.get("fees") or "", src))
    html_lead+=source_sentence(src)
    return f'<p class="lead">{html_lead}</p>'

def city_direct_answer(m,have):
    fs=m["facilities"]
    if not fs:
        return ""
    materials=[MAT_SHORT[s] for s,_ in have]
    named=CITY_NAMED.get((m["st"],m["city"]))
    site=next((f for f in fs if f["name"]==named), fs[0])
    if materials:
        if all(residency_ok_for_city(f,m) for f in fs):
            lead=f"{m['city']} residents can drop off {and_list(materials)}"
            if len(fs)==1:
                lead+=f" at {site['name']}"
            else:
                lead+=f" at {len(fs)} official sites, including {site['name']}"
        else:
            n=len(fs)
            sites=f"{n} official site" + ("" if n==1 else "s")
            lead=f"{m['city']}, {m['st']} has {sites} listed for {and_list(materials)}, including {site['name']}"
    else:
        if len(fs)==1:
            lead=f"{site['name']} is listed for {m['city']}, {m['st']}"
        else:
            lead=f"{m['city']}, {m['st']} has {len(fs)} official drop-off sites listed, including {site['name']}"
    # Hours and fees belong to one site; only attach them on single-site city pages to keep the sentence short.
    if len(fs)==1:
        sentence=attach_hours_fees(lead, site.get("hours") or "", site.get("fees") or "", site.get("source") or "")
    else:
        sentence=lead+"."
    return f'<p class="lead">{e(sentence)+source_sentence(site.get("source") or "")}</p>'


def facility_overview(f,m):
    """Sourced overview that weaves this listing's address, hours and accepted items into the copy. No invented facts."""
    name=f["name"]; addr=(f.get("address") or "").strip(); hours=(f.get("hours") or "").strip()
    accepts=(f.get("accepts") or "").strip(); fees=(f.get("fees") or "").strip()
    parts=[]
    if addr: parts.append(f"{name} is at {addr}.")
    else: parts.append(f"{name} is a listed drop-off site in {m['city']}, {m['st']}.")
    if hours: parts.append(f"Hours: {hours}.")
    if accepts:
        a=accepts.rstrip(".")
        if a and a[0].isupper() and not a[:2].isupper():
            a=a[0].lower()+a[1:]
        parts.append("It accepts "+a+".")
    if fees: parts.append("Fees: "+fees.rstrip(".")+".")
    parts.append("This is an independent source-backed listing, not the operator’s website.")
    return "<p>"+e(" ".join(parts))+"</p>"

def facility_page(f,m):
    fp=fpath(f,m)
    vis,bl=crumbs([("Home","/"),(m["state"],f"/{slug(m['st'])}/"),(m["city"],cpath(m)),(f["name"],fp)])
    rows=[]; entities=[]
    for key,label in QUESTIONS:
        answer=f["questions"][key]
        text=answer["answer"].capitalize()
        if answer["evidence"]: text+=" — "+answer["evidence"]
        rows.append(f'<tr><th scope="row">{e(label)}</th><td>{e(text)}</td></tr>')
        entities.append({"@type":"Question","name":label,"acceptedAnswer":{"@type":"Answer","text":text}})
    materials=" · ".join(f'<a href="/{ms}/">{e(n)}</a>' for ms,n,_ in mats(f))
    others=[o for o in m["facilities"] if o is not f]
    body=(vis+f'<h1>{e(H1_OVERRIDE.get(fp,f["name"]))}</h1>'+facility_direct_answer(f,m)+PAGE_INTRO.get(fp,"")+quick_reference(f,m)+facility_overview(f,m)
          +(f'<p class="note">{e(f["source_notice"])}</p>' if f.get("source_notice") else "")
          +(f'<p class="note"><strong>Past event:</strong> {e(past_event_note(f))}</p>' if is_past_event(f) else "")
          +'<section class="card"><h2>Before you go</h2><dl>'
          +''.join(f'<dt><strong>{e(label)}</strong></dt><dd>{e(value or UNKNOWN)}</dd>' for label,value in [
              ("Operator",f["operator"]),("Full address",f["address"]),("Accepted materials",f["accepts"]),
              ("Hours / collection schedule",f["hours"]),("Fees",f["fees"]),("Eligibility, ID and other notes",f["notes"])])
          +f'</dl><p><a href="{e(f["source"])}" rel="noopener">Official source and current rules</a> · Updated {e(format_updated(f["checked"]))}. Last checked {e(f["checked"])}. · <a href="{fix_mailto(fp)}">Is this info wrong? Suggest a fix</a></p></section>'
          +f'<h2>Common questions</h2><p class="meta">Question set reviewed {e(f.get("questions_reviewed",f["checked"]))}.</p><p>Yes and no apply only to the material types, users and conditions in the accompanying evidence. A fee answer of no means the listed service is free under those conditions; it does not waive eligibility rules. “Not stated by source” means no explicit answer is recorded in our source-backed listing, not that the source has no further information. Check the official source before driving.</p>'
          +'<table class="questions"><caption>Facility requirements and material acceptance</caption><thead><tr><th scope="col">Question</th><th scope="col">Answer and source-backed detail</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table>'
          +striking_questions(f,m)
          +(f'<h2>Browse accepted materials</h2><p>{materials}</p>' if materials else '<h2>Find other drop-offs by material</h2><p>These guides list other disposal options; they do not mean this facility accepts these materials. '+" · ".join(f'<a href="/{ms}/">{e(n)}</a>' for ms,n,_ in MAT)+'</p>')
          # City-scoped internal links: each material hub has a per-city section (#city-st) listing every site there that takes it.
          +(f'<p>More in {e(m["city"])}: '+" · ".join(f'<a href="/{ms}/#{slug(m["city"])}-{slug(m["st"])}">{e({"tires":"tire","batteries":"battery"}.get(ms,n.split(" (")[0].lower()))} drop-off in {e(m["city"])}</a>' for ms,n,_ in mats(f))+'</p>' if materials else '')
          +f'<p><a href="{cpath(m)}">All drop-off options in {e(m["city"])}</a> · <a href="/{slug(m['st'])}/">More drop-off sites in {e(m["state"])}</a></p>'
          +ranked_facility_links(f,m)
          +sibling_striking_links(f,m)
          +('<h2>Other facilities in this city directory</h2><ul>'+''.join(f'<li><a href="{fpath(o,m)}">{e(o["name"])}</a> — {e(o["address"])}</li>' for o in others)+'</ul>' if others else '<p>No other facilities are currently listed in this city directory. Follow the city link above for local guidance.</p>')
          +'<p class="note">Use the exact acceptance notes above: paint types, battery types, item limits and event dates matter. Do not mix chemicals or assume a material is accepted because a similar item is listed. Confirm availability with the operator.</p>')
    place=facility_place(f,m)
    webpage={"@type":"WebPage","@id":BASE+fp+"#page","url":BASE+fp,"name":f["name"],"mainEntity":{"@id":place["@id"]},"publisher":{"@id":ORG_ID},"citation":f["source"],"dateModified":f["checked"],"inLanguage":"en-US","isPartOf":{"@id":BASE+"/#website"}}
    # Many facility names are generic ("Waste Reduction Center"), so the city goes in the title.
    ttl=f'{f["name"]}, {m["city"]} {m["st"]}: hours & rules | TossMap'
    if m["city"].lower() in f["name"].lower(): ttl=f'{f["name"]} ({m["st"]}): hours, materials & rules | TossMap'
    # SEO length guard (Nov 26 2026): long names push titles past ~60 characters, so step down to shorter forms only when needed.
    short=re.sub(r"\s*\([^)]*\)","",f["name"]).strip()
    if sum(re.sub(r"\s*\([^)]*\)","",o["name"]).strip()==short for o in m["facilities"])>1: short=f["name"]  # keep titles unique
    for cand in ([f'{f["name"]} ({m["st"]}) | TossMap',f'{short} ({m["st"]}) | TossMap',f'{short}, {m["st"]}'] if m["city"].lower() in f["name"].lower()
                 else [f'{f["name"]}, {m["city"]} {m["st"]} | TossMap',f'{short}, {m["city"]} {m["st"]} | TossMap',f'{short}, {m["city"]} {m["st"]}']):
        if len(ttl)<=60: break
        ttl=cand
    mnames=[n.split(" (")[0].lower() for _,n,_ in mats(f)]
    takes=f' Takes {and_list(mnames)}.' if mnames else ''
    where=f'{"in" if m["city"].lower() in f["address"].lower() else "in the"} {m["city"]}, {m["st"]}{"" if m["city"].lower() in f["address"].lower() else " area"}'
    desc=f'{f["name"]} {where}: address, hours, fees, eligibility and official source.{takes} Last checked {f["checked"]}.'
    # Same guard for the meta description (~160 characters): drop the qualifier in parentheses, then the long phrase, never the facts.
    for cand in [f'{short} {where}: address, hours, fees, eligibility and official source.{takes} Last checked {f["checked"]}.',
                 f'{short} {where}: hours, fees, rules and official source.{takes} Checked {f["checked"]}.',
                 f'{short} {where}: hours, fees, rules and official source.{takes}',
                 f'{short} {where}: hours, fees, accepted materials and official source. Checked {f["checked"]}.']:
        if len(desc)<=160: break
        desc=cand
    page(fp,ttl,
         desc,
         body,[bl,webpage,place,{"@type":"FAQPage","mainEntity":entities}]+([event_ld(f,m,place)] if event_ld(f,m,place) else []),f["checked"])

# One-day collection events ("Event: Sat Dec 12, 2026, 8am–2pm") get schema.org Event markup, using only the listing's own date/time text.
STATE_TZ={"DC":"America/New_York","MA":"America/New_York","MD":"America/New_York","PA":"America/New_York","OH":"America/New_York","NY":"America/New_York","VA":"America/New_York","GA":"America/New_York","FL":"America/New_York","NC":"America/New_York","MI":"America/New_York","KY":"America/New_York","TX":"America/Chicago","IL":"America/Chicago","LA":"America/Chicago","TN":"America/Chicago","MO":"America/Chicago","MN":"America/Chicago","WI":"America/Chicago","OK":"America/Chicago","NE":"America/Chicago","CO":"America/Denver","UT":"America/Denver","NM":"America/Denver","AZ":"America/Phoenix","CA":"America/Los_Angeles","WA":"America/Los_Angeles","OR":"America/Los_Angeles","NV":"America/Los_Angeles","HI":"Pacific/Honolulu"}
MONTHS={m:i+1 for i,m in enumerate(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])}
def event_ld(f,m,place):
    mm=re.search(r"Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2}),\s*(20\d{2})(?:,\s*([0-9:]+(?:am|pm)?)\s*[–-]\s*([0-9:]+(?:am|pm)|noon))?",f.get("hours") or "")
    if not mm or is_past_event(f): return None
    from datetime import datetime
    from zoneinfo import ZoneInfo
    y,mo,d=int(mm.group(3)),MONTHS[mm.group(1)],int(mm.group(2))
    def stamp(tok,inherit=None):
        if not tok: return None
        t=parse_time(tok,inherit)
        if not t or m["st"] not in STATE_TZ: return None
        hh,mi=map(int,t.split(":"))
        return datetime(y,mo,d,hh,mi,tzinfo=ZoneInfo(STATE_TZ[m["st"]])).isoformat()
    endtok=mm.group(5); inh=re.search(r"(am|pm)$",endtok or "")
    start=stamp(mm.group(4),inh.group(1) if inh else None) or f"{y:04d}-{mo:02d}-{d:02d}"
    end=stamp(endtok)
    ev={"@type":"Event","name":f'{f["name"]} ({mm.group(1)} {d}, {y})',"startDate":start,"eventStatus":"https://schema.org/EventScheduled",
        "eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","location":{"@id":place["@id"]},"url":f["source"],
        "description":"Accepts: "+f["accepts"]+(". "+f["notes"] if f.get("notes") else "")}
    if end: ev["endDate"]=end
    if (f.get("fees") or "").strip().lower().startswith("free"): ev["isAccessibleForFree"]=True
    if f.get("operator") and f["operator"]!=UNKNOWN: ev["organizer"]={"@type":"Organization","name":f["operator"],"url":f["source"]}
    return ev

def and_list(xs): return ", ".join(xs[:-1])+" and "+xs[-1] if len(xs)>1 else "".join(xs)
def fac_link_text(f):
    names=[MAT_SHORT[s] for s,_,_ in mats(f)]
    return e(f["name"])+(f" — {e(and_list(names))}" if names else "")
# Dec 29 2026 metro guide sections for /ga/atlanta/ and /co/denver/. Every cell is copied from that
# facility's own listing fields or its source-backed question answers in data/facilities.json.
METRO_GUIDE_INTRO={
 ("OH","Cleveland"):"Cleveland recycling and hazardous waste drop-off sites compared: Greater Cleveland splits drop-offs across City of Cleveland sites, Cuyahoga County Solid Waste District municipal service garages, and neighboring county facilities in Lake, Medina, Geauga and Lorain counties. Use the table to compare residency rules, appointments, fees and accepted materials.",
 ("MI","Detroit"):"Detroit dump, bulk, tire and hazardous waste drop-off sites compared: Detroit residents use City DPW Citizen Bulk Drop-Off Centers (J. Fons, Southfield and Davison yards) for free bulk waste and tires, while household hazardous waste and electronics go to county or regional centers such as ERG Environmental Services (Livonia), SOCRRA (Troy) and Washtenaw County HHW (Northville).",
 ("TN","Nashville"):"Nashville convenience centers and recycling drop-off sites compared: Metro Nashville operates four convenience centers (East, Ezell Pike, Omohundro and Anderson Lane) for Davidson County residents, and Williamson County operates Grassland Convenience Center in Franklin for Williamson County residents. Compare hours, residency rules, fees and accepted materials below.",
 ("GA","Atlanta"):"Atlanta recycling and drop-off centers compared: the City of Atlanta says it has no household hazardous waste collection program and points residents to CHaRM (atlantaga.gov). The sites below are the permanent drop-offs listed for the Atlanta area, with who can use each one, whether an appointment is needed, and what it costs.",
 ("CO","Denver"):"Denver recycling and paint disposal drop-off sites compared. Denver's own household hazardous waste program is at-your-door pickup, so drop-off happens at county and operator sites around the metro. The table shows who each site serves, whether an appointment is needed, and the fees each source lists.",
}
def _qa(f,key): return (f["questions"].get(key) or {}).get("answer","not stated by source")
def _who(f):
    a=_qa(f,"residents_only")
    return {"yes":"Residents only","no":"Not limited to residents"}.get(a,"Not stated by source")
def _appt(f):
    a=_qa(f,"appointment_required")
    return {"yes":"Yes","no":"No"}.get(a,"Not stated by source")
def _mat(f,key):
    return {"yes":"Yes","no":"No"}.get(_qa(f,key),"Not stated")
def _short(s,n=230):
    s=(s or "").strip()
    if not s: return "Not listed; check source"
    if len(s)<=n: return s
    cut=s[:n].rsplit(" ",1)[0].rstrip(";,.")
    return cut+"…"
def metro_guide(m):
    intro=METRO_GUIDE_INTRO.get((m["st"],m["city"]))
    if not intro: return ""
    fs=m["facilities"]
    rows=""
    for f in fs:
        rows+=(f'<tr><td><a href="{fpath(f,m)}">{e(f["name"])}</a><br><span class="meta">{e(f["address"])}</span></td>'
               f'<td>{e(f["hours"])}</td><td>{e(_who(f))}</td><td>{e(_appt(f))}</td><td>{e(_short(f["fees"]))}</td>'
               f'<td>{_mat(f,"paint")}</td><td>{_mat(f,"e_waste")}</td><td>{_mat(f,"tires")}</td></tr>')
    table=('<div style="overflow-x:auto"><table class="questions"><caption>Drop-off sites in the '+e(m["city"])+' area: eligibility, appointments, fees and materials</caption>'
           '<thead><tr><th scope="col">Site</th><th scope="col">Hours</th><th scope="col">Who can use it</th><th scope="col">Appointment</th><th scope="col">Fees</th>'
           '<th scope="col">Paint</th><th scope="col">Electronics</th><th scope="col">Tires</th></tr></thead><tbody>'+rows+'</tbody></table></div>'
           '<p class="meta">“Yes” and “No” come from each listing’s source-backed answers. “Not stated” means the listing’s source does not say; it does not mean no. Fees are shortened here; each facility page and its official source has the full fee text.</p>')
    mats_html=""
    for key,label,hub in [("paint","paint","paint"),("e_waste","electronics","e-waste"),("tires","tires","tires"),("batteries","batteries","batteries"),("motor_oil","motor oil","motor-oil"),("household_chemicals","household chemicals","household-chemicals")]:
        yes=[f for f in fs if _qa(f,key)=="yes"]
        if not yes: continue
        mats_html+=(f'<h3>{e({"tires":"Tire"}.get(key,label[0].upper()+label[1:]))} drop-off in {e(m["city"])}</h3><ul>'
                    +"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a> ({e(f["address"])}): {e(f["hours"])}</li>' for f in yes)
                    +f'</ul><p class="meta">More places: <a href="/{hub}/">{e(label)} drop-off sites by city</a>.</p>')
    appt_yes=[f for f in fs if _qa(f,"appointment_required")=="yes"]
    appt_no=[f for f in fs if _qa(f,"appointment_required")=="no"]
    appt=""
    if appt_yes or appt_no:
        appt='<h3>Appointments</h3><ul>'
        if appt_yes: appt+='<li>Appointment or reservation required: '+", ".join(f'<a href="{fpath(f,m)}">{e(f["name"])}</a>' for f in appt_yes)+'.</li>'
        if appt_no: appt+='<li>No appointment needed, per the source: '+", ".join(f'<a href="{fpath(f,m)}">{e(f["name"])}</a>' for f in appt_no)+'.</li>'
        appt+='</ul>'
    res_yes=[f for f in fs if _qa(f,"residents_only")=="yes"]
    res=""
    if res_yes:
        res='<h3>Residency rules</h3><ul>'+"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a>: {e(_short(f["notes"],260))}</li>' for f in res_yes)+'</ul>'
    return (f'<section class="card" id="compare"><h2>{e(m["city"])} drop-off sites compared</h2><p>{e(intro)}</p>{table}{appt}{res}'
            f'<h3>Where to take each material</h3>{mats_html}</section>')

# Weekend quick list on larger city pages, derived only from each listing's own hours text ("closed Sun" segments ignored).
WKND=re.compile(r"(?i)\b(Sat|Sun)(urday|day)?s?\b|\bdaily\b|\b(7|seven) days\b")
def weekend_block(m):
    fs=[f for f in m["facilities"] if WKND.search(re.sub(r"(?i)closed[^;)]*","",f.get("hours","")))]
    if len(m["facilities"])<6 or not fs: return ""
    return (f'<h2>Weekend drop-off options in {e(m["city"])}</h2><p>{plural(len(fs),"listed site")} in this directory show Saturday or Sunday hours. Check the hours on each listing and the official source before you go.</p><ul>'
            +"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a>: {e(f["hours"])}</li>' for f in fs)+"</ul>")
def plural(n,w): return f"{n} {w}{'' if n==1 else 's'}"
matidx={s:[] for s,_,_ in MAT}
for m in D:
    for f in m["facilities"]:
        for s,_,_ in mats(f):
            if m not in matidx[s]: matidx[s].append(m)
for (sn,st),ms in sorted(states.items()):
    sp=f"/{slug(st)}/"
    for m in ms:
        cp=cpath(m); fs=m["facilities"]
        chk=max([f["checked"] for f in fs],default=None)
        note=f'<p class="note">{e(m["note"])}</p>' if m["note"] else ""
        vis,bl=crumbs([("Home","/"),(sn,sp),(m["city"],cp)])
        have=[(s,n) for s,n,_ in MAT if m in matidx[s]]
        nearby=[o for o in ms if o is not m]
        ans_html,faq=faq_block(city_qas(m, have))
        # H1 names only materials this city's listings actually accept (same source-backed index as the title), not a fixed phrase.
        hs={s for s,_ in have}; hl=[w for k,w in MAT_H1.items() if k in hs][:3]
        h1=f'Where to dump {and_list(hl) if hl else "household hazardous waste"} in {m["city"]}, {st}'
        named=CITY_NAMED.get((m["st"],m["city"]))
        if named and any(f["name"]==named for f in fs): h1=f'{named}: where to dump {and_list(hl) if hl else "household hazardous waste"} in {m["city"]}, {st}'
        h1=H1_OVERRIDE.get(cp,h1)
        body=(vis+f'<h1>{e(h1)}</h1>'+city_direct_answer(m, have)+PAGE_INTRO.get(cp,"")+freshness_html(fs)+note+city_striking_links(m)+ans_html
              +"".join(fac(f,m) for f in fs)+("<p>No permanent drop-off site listed yet. See the note above for event-based or alternate official options, and check back after the next source review.</p>" if not fs else "")
              +most_searched_block(m)
              +metro_guide(m)
              +weekend_block(m)
              +(('<h2>By material</h2>'+"".join(f'<h3><a href="/{s}/">{e(n)} drop-off</a></h3><ul>'+"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a></li>' for f in m["facilities"] if any(x[0]==s for x in mats(f)))+"</ul>" for s,n in have)) if have else "")
              +f'<p class="meta">Run a local site? <a href="/embed/">Embed this list for free</a>.</p>'+(f'<h2>Other cities in {e(sn)}</h2><ul>'+"".join(f'<li><a href="{cpath(o)}">{e(o["city"])}</a></li>' for o in nearby)+"</ul>" if nearby else "")
              +signup_box())
        short={"Electronics (e-waste)":"e-waste","Household chemicals":"chemicals"}
        tl=[short.get(n,n).lower() for _,n in have if n!="Household chemicals"][:3]
        title=f"Where to dump {', '.join(tl[:-1])+' & '+tl[-1] if len(tl)>1 else (tl[0] if tl else 'hazardous waste')} in {m['city']}, {st} | TossMap"
        # SEO length guard (Nov 29 2026): city titles over 70 chars name the first two materials only.
        if len(title)>70 and len(tl)>2: title=f"Where to dump {tl[0]} & {tl[1]} in {m['city']}, {st} | TossMap"
        what=", ".join(n.split(" (")[0].lower() for _,n in have[:4]) or "household hazardous waste"
        desc=(f"{plural(len(fs),'official drop-off site')} in {m['city']}, {st} for {what}: addresses, hours, fees and source links, last checked {chk}." if fs
              else f"How {m['city']}, {st} handles household hazardous waste, from official sources.")
        # SEO length guard (Nov 27 2026): city metas over 160 chars drop "official", then shorten the trailer, never the facts.
        if fs and len(desc)>160:
            desc=f"{plural(len(fs),'drop-off site')} in {m['city']}, {st} for {what}: addresses, hours, fees and source links, last checked {chk}."
        if fs and len(desc)>160:
            desc=f"{plural(len(fs),'drop-off site')} in {m['city']}, {st} for {what}: addresses, hours, fees and sources, last checked {chk}."
        collection={"@type":"CollectionPage","@id":BASE+cp+"#page","url":BASE+cp,"name":h1,"publisher":{"@id":ORG_ID},"isPartOf":{"@id":BASE+"/#website"},"inLanguage":"en-US"}
        if chk: collection["dateModified"]=chk
        cites=unique_sources(fs)
        if cites: collection["citation"]=[{"@type":"WebPage","url":u} for u in cites]
        # City pages: ItemList of the facility pages they link to (same names and URLs as the visible cards).
        sites=[]
        if fs:
            collection["mainEntity"]={"@id":BASE+cp+"#sites"}
            sites=[{"@type":"ItemList","@id":BASE+cp+"#sites","name":f'Official drop-off sites in {m["city"]}, {st}',"numberOfItems":len(fs),
                    "itemListElement":[{"@type":"ListItem","position":k+1,"name":f["name"],"url":BASE+fpath(f,m)} for k,f in enumerate(fs)]}]
        graph=[bl,collection]+sites+[ldj(f,m) for f in fs]+([faq] if faq else [])
        page(cp,title,desc,body,graph,chk)
    vis,bl=crumbs([("Home","/"),(sn,sp)])
    nst=sum(len(m["facilities"]) for m in ms)
    def state_city_block(m):
        mh=[(s,n) for s,n,_ in MAT if m in matidx[s]]
        head=f'<h2><a href="{cpath(m)}">{e(m["city"])}</a> ({plural(len(m["facilities"]),"site")})</h2>'
        mats_line=('<p class="tags">'+" ".join(f'<a href="/{s}/">{e(n.split(" (")[0].lower())}</a>' for s,n in mh)+"</p>") if mh else ""
        items="".join(f'<li><a href="{fpath(f,m)}">{fac_link_text(f)}</a></li>' for f in m["facilities"])
        return head+mats_line+(f"<ul>{items}</ul>" if items else "")
    st_fs=[f for m in ms for f in m["facilities"]]
    st_chk=max([f["checked"] for f in st_fs],default=None)
    st_collection={"@type":"CollectionPage","@id":BASE+sp+"#page","url":BASE+sp,"name":f"Hazardous waste drop-off in {sn}","publisher":{"@id":ORG_ID},"isPartOf":{"@id":BASE+"/#website"},"mainEntity":{"@id":BASE+sp+"#cities"},"inLanguage":"en-US"}
    if st_chk: st_collection["dateModified"]=st_chk
    st_matl=[n.split(" (")[0].lower() for s,n,_ in MAT if any(m in matidx[s] for m in ms)]
    st_mats=and_list(st_matl) or "household hazardous waste"
    st_desc=f"{plural(nst,'official drop-off site')} in {sn} ({', '.join(m['city'] for m in ms)}) for {st_mats}, with source links."
    # SEO length guard (Nov 26 2026): states with many metros name the first three and count the rest.
    if len(st_desc)>160 and len(ms)>3: st_desc=f"{plural(nst,'official drop-off site')} in {sn} ({', '.join(m['city'] for m in ms[:3])} and {len(ms)-3} more) for {st_mats}, with source links."
    if len(st_desc)>160 and len(st_matl)>3: st_desc=f"{plural(nst,'official drop-off site')} in {sn} ({', '.join(m['city'] for m in ms[:3])}{f' and {len(ms)-3} more' if len(ms)>3 else ''}) for {', '.join(st_matl[:3])} and more, with source links."
    page(sp,(f"Hazardous waste, paint & e-waste drop-off in {sn} | TossMap" if len(sn)<=18 else f"Hazardous waste & e-waste drop-off in {sn} | TossMap"),
         st_desc,
         vis+f'<h1>Hazardous waste drop-off in {e(sn)}</h1>'+freshness_html(st_fs)+f'<p>{plural(nst,"official drop-off site")} across {plural(len(ms),"metro area")} in {e(sn)}. Each city page lists addresses, hours, fees, eligibility rules and a link to the official source, with the date we last checked it.</p>'+"".join(state_city_block(m) for m in ms)+(
          '<section class="card" id="other-metros"><h2>Popular drop-off guides in other metros</h2>'
          '<p>Looking for verified drop-off hours, residency rules and fees in other major metros? These guides cover municipal convenience centers, bulk/tire yards and county HHW sites:</p>'
          '<ul>'
          '<li><a href="/oh/cleveland/">Cleveland, OH recycling &amp; hazardous waste drop-off guide</a> — {cleveland_sites} sites, including <a href="/oh/cleveland/shaker-heights-public-works/">Shaker Heights Public Works</a> and <a href="/oh/cleveland/ret3-job-corp-electronics-drop-off/">RET3 Job Corp. electronics drop-off</a>.</li>'
          '<li><a href="/mi/detroit/">Detroit, MI dump, bulk, tire &amp; HHW drop-off guide</a> — {detroit_sites} sites, including <a href="/mi/detroit/detroit-dpw-j-fons-yard/">Detroit DPW J. Fons Yard</a>, <a href="/mi/detroit/detroit-dpw-southfield-yard/">Detroit DPW Southfield Yard</a> and <a href="/mi/detroit/socrra-recycling-drop-off-center-troy/">SOCRRA Troy drop-off center</a>.</li>'
          '<li><a href="/tn/nashville/">Nashville, TN convenience centers &amp; recycling drop-off guide</a> — {nashville_sites} sites, including <a href="/tn/nashville/east-convenience-center/">East Convenience Center</a> and <a href="/tn/nashville/anderson-lane-convenience-center/">Anderson Lane Convenience Center</a>.</li>'
          '</ul></section>'
          if sp in ("/va/","/ca/") else ""
         ),
         # State hubs: CollectionPage + ItemList of the city pages they link to (same names and URLs as the visible list).
         [bl,st_collection,
          {"@type":"ItemList","@id":BASE+sp+"#cities","name":f"{sn} metro areas with official drop-off sites","numberOfItems":len(ms),"itemListElement":[{"@type":"ListItem","position":k+1,"name":f'{m["city"]}, {m["st"]}',"url":BASE+cpath(m)} for k,m in enumerate(ms)]}],
         st_chk)
for s,n,_ in MAT:
    ms=sorted(matidx[s],key=lambda x:x["city"]); low=n.split(" (")[0].lower()
    vis,bl=crumbs([("Home","/"),(n,f"/{s}/")])
    hits=[(m,[f for f in m["facilities"] if any(x[0]==s for x in mats(f))]) for m in ms]
    nsites=sum(len(fs) for _,fs in hits); nmetros=len(ms)
    title,h1,desc=material_seo(s,n,nsites,nmetros)
    ans_html,faq=faq_block(material_page_qas(s,n,nsites,nmetros))
    body=(vis+f"<h1>{e(h1)}</h1>"+freshness_html([f for _,fs in hits for f in fs])+f"<p>{plural(nsites,'official drop-off site')} in {plural(nmetros,'metro area')} list {e(low)} as accepted. Rules, limits and residency requirements vary, so check each listing's source link before you go.</p>"
      +ans_html+material_striking_links(s)
      +"<ul class=grid>"+"".join(f'<li><a href="#{slug(m["city"])}-{slug(m["st"])}">{e(m["city"])}, {m["st"]}</a></li>' for m in ms)+"</ul>"
      +"".join(f'<h2 id="{slug(m["city"])}-{slug(m["st"])}">{e(low.capitalize())} drop-off in <a href="{cpath(m)}">{e(m["city"])}, {m["st"]}</a></h2><ul>'
               +"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a> — {e(f["address"])}<span class="meta"> · checked {f["checked"]}</span></li>' for f in fs)+"</ul>" for m,fs in hits)
      +"<p>Other materials: "+" · ".join(f'<a href="/{o}/">{e(on)}</a>' for o,on,_ in MAT if o!=s)+"</p>"
      +signup_box())
    il={"@type":"ItemList","name":f"{n} drop-off sites by city","numberOfItems":nsites,"itemListElement":[{"@type":"ListItem","position":k+1,"name":f'{f["name"]} ({m["city"]}, {m["st"]})',"url":f'{BASE}{fpath(f,m)}'} for k,(m,f) in enumerate((m,f) for m,fs in hits for f in fs)]}
    mat_fs=[f for _,fs in hits for f in fs]
    mat_chk=max([f["checked"] for f in mat_fs],default=None)
    collection={"@type":"CollectionPage","@id":BASE+f"/{s}/#page","url":BASE+f"/{s}/","name":h1,"publisher":{"@id":ORG_ID},"inLanguage":"en-US"}
    if mat_chk: collection["dateModified"]=mat_chk
    graph=[bl,collection,il]+([faq] if faq else [])
    page(f"/{s}/",title,desc,body,graph,mat_chk)
n=sum(len(m["facilities"]) for m in D)
# Home page crawl paths: (1) upcoming dated collection days parsed only from each listing's own hours text, dropped once past;
# (2) the most recently added/re-checked listings so new facility pages get a link from the home page.
EVDATE=re.compile(r"(?:Event:\s*|Collection days:\s*|next:\s*)(?:(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2})(?:[–-]\d{1,2})?,\s*(20\d{2})")
def next_date(f):
    mm=EVDATE.search(f.get("hours") or "")
    return f"{int(mm.group(3)):04d}-{MONTHS[mm.group(1)]:02d}-{int(mm.group(2)):02d}" if mm else None
upcoming=sorted(((d,m,f) for m in D for f in m["facilities"] for d in [next_date(f)] if d and d>=TODAY),key=lambda x:(x[0],x[1]["city"],x[2]["name"]))
recent=sorted(((f["checked"],m,f) for m in D for f in m["facilities"]),key=lambda x:(x[0],x[1]["city"],x[2]["name"]),reverse=True)[:12]
home_events=(f"<h2>Upcoming collection days</h2><p class=\"meta\">As of {TODAY}.</p><ul>"+"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a> ({e(m["city"])}, {m["st"]}) — {datetime.date.fromisoformat(d).strftime("%a %b %-d, %Y")}</li>' for d,m,f in upcoming)+"</ul><p class=\"meta\">Dates come from each official source; confirm before you go.</p>") if upcoming else ""
home_recent=("<h2>Recently added or re-checked</h2><ul>"+"".join(f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a> — {e(m["city"])}, {m["st"]}<span class="meta"> · checked {f["checked"]}</span></li>' for c,m,f in recent)+"</ul>")
home=(f"<h1>Where do I take paint, chemicals, batteries, electronics &amp; tires?</h1><p>{n} drop-off sites from official government and operator sources across {len(D)} US metros. Every listing links to its source and shows when we last checked it.</p>"
 "<h2>By material</h2><p class=tags>"+" ".join(f'<a href="/{s}/">{e(nm)}</a>' for s,nm,_ in MAT)+"</p>"
 "<h2>By city</h2><ul class=grid>"+"".join(f'<li><a href="{cpath(m)}">{e(m["city"])}, {m["st"]}</a></li>' for m in sorted(D,key=lambda x:x["city"]))+"</ul><h2>By state</h2><ul class=grid>"+"".join(f'<li><a href="/{slug(st)}/">{e(sn)}</a></li>' for sn,st in sorted(states))+"</ul>"+home_events+home_striking_links()+home_recent+'<h2>Dataset for developers and AI agents</h2><p>The listings on this site are also available as a structured dataset, with a free sample and paid API access for agents. See the <a href="/data/">TossMap data page</a>.</p>'+signup_box())
page("/","TossMap: where to dump paint, hazardous waste, e-waste & tires by city","Find official drop-off sites for paint, chemicals, batteries, electronics and tires in 50+ US metros: addresses, hours, fees and sources, checked regularly.",home,
     [{"@type":"Organization","@id":ORG_ID,"name":"TossMap","url":BASE+"/"},{"@type":"WebSite","@id":BASE+"/#website","name":"TossMap","url":BASE+"/","publisher":{"@id":ORG_ID}}],max(f["checked"] for m in D for f in m["facilities"]))
page("/privacy.html","Privacy policy: no cookies, and we do not sell your email | TossMap","TossMap privacy policy: no cookies on our pages; newsletter sign-ups are handled by Kit and we do not sell your email.","<h1>Privacy</h1><p>TossMap sets no cookies. We use GoatCounter, a privacy-friendly analytics service that does not track individuals.</p><p>If you sign up for the <a href=\"/newsletter/\">TossMap newsletter</a>, your email is collected by Kit, our email provider, so we can send drop-off updates. We do not sell your email. Kit will send a confirmation email first, and you can unsubscribe anytime.</p><p>If ads are added, ad partners may use cookies; this page will be updated before that happens.</p><p>Listings come from public government sources and may change; confirm with the source before visiting.</p>")
open(f"{OUT}/404.html","w").write(open(f"{OUT}/index.html").read().replace("<h1>","<h1>Page not found.</h1><h2>",1).replace("</h1><p>","</h2><p>",1).replace(f'<link rel="canonical" href="{BASE}/">','<meta name="robots" content="noindex">').replace('<title>TossMap: where to dump paint, hazardous waste, e-waste &amp; tires</title>','<title>Page not found | TossMap</title>').replace('<meta name="description" content="Find official drop-off sites for paint, chemicals, batteries, electronics and tires in 50+ US metros: addresses, hours, fees and sources, checked regularly.">','<meta name="description" content="The TossMap page you requested was not found. Browse drop-off sites by state and city or use the home page to find disposal locations.">'))
# EMBED: compact, noindex widget per city for other sites (free iframe snippet)
EMB_CSS="body{margin:0;font:14px/1.45 system-ui,sans-serif;color:#1d2a24;background:#fff}.w{padding:12px}.w h2{font-size:16px;margin:0 0 8px}.f{border-top:1px solid #e3e8e4;padding:8px 0}.f b{display:block}.m{font-size:12px;color:#5b6b63}a{color:#1f6b4d}.by{font-size:12px;margin-top:8px}"
def snippet(m): return f'<iframe src="{BASE}/embed{cpath(m)}" title="Hazardous waste drop-off sites in {e(m["city"])} (TossMap)" width="100%" height="460" style="border:1px solid #dfe5e0;border-radius:8px" loading="lazy"></iframe>'
for m in D:
    p=f"{OUT}/embed{cpath(m)}index.html"; os.makedirs(os.path.dirname(p),exist_ok=True)
    fs="".join(f'<div class="f"><b>{e(f["name"])}</b>{e(f["address"])}<br>Accepts: {e(f["accepts"])}<br>Hours: {e(f["hours"])}<div class="m"><a href="{e(f["source"])}" target="_blank" rel="nofollow noopener">Official source</a> · checked {f["checked"]}</div></div>' for f in m["facilities"]) or f'<p>{e(m["note"]) or "No permanent drop-off site found in official sources."}</p>'
    open(p,"w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="canonical" href="{BASE}{cpath(m)}"><title>Drop-off sites in {e(m["city"])} | TossMap</title><style>{EMB_CSS}</style>{ICONS}{GC}</head><body><div class="w"><h2>Where to drop off hazardous waste in {e(m["city"])}, {m["st"]}</h2>{fs}<div class="by">Full list and updates at <a href="{BASE}{cpath(m)}" target="_blank">TossMap</a></div></div></body></html>')
ex=sorted(D,key=lambda x:-len(x["facilities"]))[0]
emb_body=(crumbs([("Home","/"),("Embed","/embed/")])[0]+"<h1>Free drop-off map widget for your website</h1><p>City pages, libraries, neighborhood groups and local news sites can embed TossMap's list of official drop-off sites for any metro. It's free, needs no account, sets no cookies, and updates whenever we re-check the listings.</p>"
 f"<h2>How to add it</h2><p>Copy this snippet into your page and change the city path if you like:</p><pre style='white-space:pre-wrap;background:#fff;border:1px solid #dfe5e0;padding:10px'>{e(snippet(ex))}</pre>"
 f"<h2>Preview ({e(ex['city'])})</h2>{snippet(ex)}<h2>Snippet for every city</h2><ul class=grid>"+"".join(f'<li><a href="/embed{cpath(m)}">{e(m["city"])}, {m["st"]}</a></li>' for m in sorted(D,key=lambda x:x["city"]))+"</ul>")
page("/embed/","Free hazardous waste drop-off widget for your website | TossMap","Embed a free, cookie-free list of official paint, chemical, e-waste and tire drop-off sites for your city on any website.",emb_body,[crumbs([("Home","/"),("Embed","/embed/")])[1]])

SUPPORT="toolshed@mail.grokbot.com"
city_vis,city_bl=crumbs([("Home","/"),("For cities","/for-cities/")])
city_body=(city_vis+"<h1>TossMap for cities and waste districts</h1>"
 "<p>Give residents one accurate place to find tire, paint, e-waste, and household-chemical drop-offs—without building another directory. Official listings stay free and sourced. Support: <a href=\"mailto:"+SUPPORT+"\">"+SUPPORT+"</a>.</p>"
 "<div class=card><h3>What you get</h3><ul>"
 "<li><b>Branded city embed</b> — your city name (seal optional), hosted and updated when official sources change.</li>"
 "<li><b>Verified listings only</b> — every site has a source link and a last-checked date.</li>"
 "<li><b>Event callouts</b> — upcoming HHW or free-landfill days when your city publishes them.</li>"
 "<li><b>Simple analytics</b> — quarterly note on embed traffic (cookie-free on our side).</li></ul></div>"
 "<div class=card><h3>Suggested annual pricing</h3><ul>"
 "<li><b>Starter</b> — city embed + listing updates: $500–$1,200</li>"
 "<li><b>Standard</b> — Starter + event callouts + quarterly traffic note: $1,500–$3,000</li>"
 "<li><b>District</b> — multi-city / county coverage: custom</li></ul>"
 "<p>Pilot: 90 days free for one city page if you publish the embed on an official .gov page and share one sentence of feedback.</p></div>"
 "<div class=card><h3>Next step</h3><p>Email <a href=\"mailto:"+SUPPORT+"\">"+SUPPORT+"</a> with your city and preferred package. We send a one-line embed snippet and a short terms sheet. Free embed docs: <a href=\"/embed/\">/embed/</a>.</p></div>")
page("/for-cities/","TossMap for cities | branded drop-off embed","Offer for municipalities: embed TossMap’s verified hazardous-waste drop-off list on your .gov site.",city_body,[city_bl])
partner_vis,partner_bl=crumbs([("Home","/"),("Partners","/partners/")])
partner_body=(partner_vis+"<h1>TossMap partner placements</h1>"
 "<p>For tire shops, e-waste recyclers, and paint / HHW handlers. Partner spots are clearly labeled and never replace official city listings. Support: <a href=\"mailto:"+SUPPORT+"\">"+SUPPORT+"</a>.</p>"
 "<div class=card><h3>What you get</h3><ul>"
 "<li><b>Labeled partner card</b> — name, address, materials, hours, and link, marked Partner.</li>"
 "<li><b>City + material pages</b> — your metro page and matching material hubs where relevant.</li>"
 "<li><b>Source &amp; check date</b> — we verify acceptance rules; stale partners come down.</li>"
 "<li><b>Optional pickup leads</b> — haul-away inquiries routed to you (separate per-lead fee).</li></ul></div>"
 "<div class=card><h3>Suggested pricing</h3><ul>"
 "<li><b>City partner</b> — one metro, one materials set: $99–$249 / month</li>"
 "<li><b>Metro + materials</b> — city page plus 1–2 material hubs: $199–$399 / month</li>"
 "<li><b>Pickup leads</b> — qualified inquiry: $15–$40 / lead</li></ul>"
 "<p>First month free with proof of materials accepted and a website or photo we can cite. Cancel anytime; we remove the card within a week.</p></div>"
 "<div class=card><h3>Trust rules</h3><ul>"
 "<li>Official government and operator listings stay free and are not buried.</li>"
 "<li>No fake reviews and no “#1 dump site” claims.</li>"
 "<li>Tell us when acceptance rules change.</li></ul></div>"
 "<div class=card><h3>Next step</h3><p>Email <a href=\"mailto:"+SUPPORT+"\">"+SUPPORT+"</a> with your city, materials, website, and preferred package. We send a draft partner card for approval before it goes live.</p></div>")
page("/partners/","TossMap partners | tire & e-waste placements","Labeled partner placements on TossMap for tire shops and e-waste recyclers. Official listings stay free.",partner_body,[partner_bl])

nl_vis,nl_bl=crumbs([("Home","/"),("Newsletter","/newsletter/")])
nl_body=(nl_vis+"<h1>Get local drop-off updates, hazardous-waste days and new locations</h1>"
 "<p>The TossMap newsletter is free. About once a week we send new official listings, upcoming household hazardous-waste collection days, and one short disposal tip. You can unsubscribe anytime.</p>"
 "<div class=\"signup\">"+signup_form()+
 "<p class=\"meta\">When you sign up, Kit (our email provider) will send a confirmation email first. We will not add you until you confirm that address. We do not sell your email.</p></div>"
 "<p>If the form does not work, you can also use the <a href=\""+KIT_HOSTED+"\">hosted sign-up page</a>.</p>"
 "<h2>Privacy</h2><p>This form does not set cookies or add any trackers beyond the GoatCounter analytics already used on TossMap. Your email is stored by Kit so we can send the newsletter. See our <a href=\"/privacy.html\">privacy policy</a>.</p>")
page("/newsletter/","Get local drop-off updates | TossMap","Free TossMap newsletter: local drop-off updates, hazardous-waste days and new locations. About weekly, unsubscribe anytime. We do not sell your email.",nl_body,[nl_bl])


def link_urls(text):
    """Escape text and wrap each URL in a link, in one pass so shorter URLs cannot nest."""
    parts=[]; last=0
    for m in re.finditer(r"https://[^\s]+", text):
        parts.append(e(text[last:m.start()]))
        url=m.group(0); trailing=""
        while url and url[-1] in ".,;:)?!":
            trailing=url[-1]+trailing
            url=url[:-1]
        parts.append(f'<a href="{e(url)}">{e(url)}</a>{e(trailing)}' if url else e(m.group(0)))
        last=m.end()
    parts.append(e(text[last:]))
    return "".join(parts)

def write_data_page():
    """Public /data page plus a 10-row free sample. Prices appear only in the access section."""
    nfac=sum(len(m["facilities"]) for m in D)
    nmetros=len(D)
    nstates=len(states)
    checked_dates=sorted(f["checked"] for m in D for f in m["facilities"])
    oldest,newest=(checked_dates[0],checked_dates[-1]) if checked_dates else ("","")
    mat_counts=[]
    for s,nm,_ in MAT:
        key={"e-waste":"e_waste","motor-oil":"motor_oil","household-chemicals":"household_chemicals"}.get(s,s)
        nmat=sum(1 for m in D for f in m["facilities"] if f["questions"][key]["answer"]=="yes")
        nmat_metros=sum(1 for m in D if any(f["questions"][key]["answer"]=="yes" for f in m["facilities"]))
        mat_counts.append((s,nm,nmat,nmat_metros))
    sample=[]
    for m in sorted(D,key=lambda x:(x["city"],x["st"])):
        if m["facilities"]:
            sample.append((m,m["facilities"][0]))
        if len(sample)==10:
            break
    def row(m,f):
        q=f.get("questions") or {}
        def ans(k):
            return (q.get(k) or {}).get("answer") or ""
        return {
            "name":f["name"],
            "slug":f["slug"],
            "city":m["city"],
            "state":m["st"],
            "address":f["address"],
            "hours":f["hours"],
            "accepts":f["accepts"],
            "fees":f.get("fees") or "",
            "notes":f.get("notes") or "",
            "operator":f.get("operator") or "",
            "source":f["source"],
            "checked":f["checked"],
            "page":BASE+fpath(f,m),
            "residents_only":ans("residents_only"),
            "id_required":ans("id_required"),
            "appointment_required":ans("appointment_required"),
            "fee_charged":ans("fee_charged"),
            "businesses_accepted":ans("businesses_accepted"),
            "quantity_limits":ans("quantity_limits"),
            "paint":ans("paint"),
            "e_waste":ans("e_waste"),
            "tires":ans("tires"),
            "batteries":ans("batteries"),
            "motor_oil":ans("motor_oil"),
            "household_chemicals":ans("household_chemicals"),
        }
    rows=[row(m,f) for m,f in sample]
    disclaimer="Confirm with the operator before driving; a listing does not guarantee acceptance."
    sample_doc={
        "generated":TODAY,
        "note":"Free sample of 10 listings from the TossMap website dataset. This is not the complete dataset.",
        "disclaimer":disclaimer,
        "license":"CC BY 4.0",
        "license_url":BASE+"/data/license/",
        "attribution":"TossMap (tossmap.com)",
        "listings":rows,
    }
    os.makedirs(f"{OUT}/data",exist_ok=True)
    open(f"{OUT}/data/sample.json","w").write(json.dumps(sample_doc,ensure_ascii=False,indent=2)+"\n")
    fieldnames=list(rows[0].keys()) if rows else []
    with open(f"{OUT}/data/sample.csv","w",newline="",encoding="utf-8") as fh:
        fh.write("# TossMap 10-listing sample. License: CC BY 4.0. Credit: TossMap (tossmap.com). Terms: https://tossmap.com/data/license/\n")
        w=csv.DictWriter(fh,fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    # Access wording is prescribed and must appear once, in this section only.
    access=("Data access for AI agents: TossMap's verified drop-off data is available through a pay-per-call API at "
            "https://api.tossmap.com (x402, USDC on Base). Coverage checks are free and the first 3 searches per day "
            "are free. After that, searches cost $0.01, facility records $0.005, and the full dataset snapshot $2. "
            "A one-city snapshot costs $0.25 at GET https://api.tossmap.com/v1/snapshot/{metro} and returns every listing for one metro. "
            "Metro slugs are listed at https://api.tossmap.com/v1/coverage. "
            "MCP server: https://api.tossmap.com/mcp. Details: https://api.tossmap.com/llms.txt.")
    mat_lis="".join(f"<li><a href=\"/{s}/\">{e(nm)}</a>: {nmat} listings in {nmat_metros} metro{'s' if nmat_metros!=1 else ''}</li>"
                    for s,nm,nmat,nmat_metros in mat_counts)
    ev_lis="".join(
        f'<li><a href="{fpath(f,m)}">{e(f["name"])}</a> ({e(m["city"])}, {m["st"]}) — {datetime.date.fromisoformat(d).strftime("%a %b %-d, %Y")}</li>'
        for d,m,f in upcoming
    )
    ev_block=(f"<p>When an official source publishes a specific collection-day date, TossMap records it in the listing hours. "
              f"Upcoming dated events in the current website dataset, as of {TODAY}:</p><ul>{ev_lis}</ul>"
              if upcoming else
              f"<p>When an official source publishes a specific collection-day date, TossMap records it in the listing hours. "
              f"As of {TODAY}, no upcoming dated collection events are in the current website dataset.</p>")
    vis,bl=crumbs([("Home","/"),("Data","/data/")])
    body=(vis+
          "<h1>TossMap data: verified US drop-off listings</h1>"
          f"<p class=\"lead\">TossMap is a source-backed directory of places that accept household materials such as paint, electronics, tires, batteries, motor oil and household chemicals. This page describes the current website dataset for people and AI agents who want a sample or paid access. {e(disclaimer)}</p>"
          "<h2>Coverage</h2>"
          f"<p>Figures below are computed from TossMap's current website dataset at build time ({TODAY}). For the live API catalog size, see <a href=\"https://api.tossmap.com/v1/meta\">https://api.tossmap.com/v1/meta</a>.</p>"
          "<ul class=\"facts\">"
          f"<li><strong>{nfac}</strong> drop-off facilities</li>"
          f"<li><strong>{nmetros}</strong> US metro areas in <strong>{nstates}</strong> states</li>"
          f"<li>Six material types, with listing counts:</li></ul>"
          f"<ul>{mat_lis}</ul>"
          f"<p class=\"meta\">Last-checked dates in this build range from {oldest} to {newest}.</p>"
          "<h2>Fields</h2>"
          "<p>Each listing includes:</p>"
          "<ul>"
          "<li>Name, address, city and state</li>"
          "<li>Hours or published collection-day text</li>"
          "<li>Accepted materials, as stated by the official source</li>"
          "<li>Fees, when the source states them</li>"
          "<li>Eligibility notes (for example residency, ID or appointment rules)</li>"
          "<li>Operator name</li>"
          "<li>Official source URL and last-checked date</li>"
          "<li>Structured yes / no / not-stated answers for residency, ID, appointments, fees, businesses, quantity limits and the six material types</li>"
          "</ul>"
          "<h2>Sourcing</h2>"
          "<p>Every listing is verified against an official government or facility-operator source. Each record includes that source link and the date TossMap last checked it. TossMap does not operate the listed facilities.</p>"
          "<h2>Re-check cadence</h2>"
          "<p>Listings are re-checked on a rolling basis against their official sources. A new last-checked date is recorded when a listing is reviewed. Hours, fees and accepted materials can change after that date, so confirm with the linked operator before driving.</p>"
          "<h2>Collection-day dates</h2>"
          +ev_block+
          "<h2>Free sample</h2>"
          f"<p>A free 10-listing sample from this website dataset, generated at build time, is available as <a href=\"/data/sample.json\">JSON</a> and <a href=\"/data/sample.csv\">CSV</a>. It is a sample only, not the complete dataset. The sample and the public pages on tossmap.com are licensed under <a href=\"https://creativecommons.org/licenses/by/4.0/\">CC BY 4.0</a>; please credit TossMap (tossmap.com). {e(disclaimer)}</p>"
          "<h2>Data access for AI agents</h2>"
          f"<p>{link_urls(access)}</p>"
          "<p>There is no checkout form. An agent calls the API, receives a payment challenge when a paid endpoint requires one, signs it, and retries. Coverage metadata is also at <a href=\"https://api.tossmap.com/.well-known/x402\">https://api.tossmap.com/.well-known/x402</a>. The OpenAPI specification is at <a href=\"https://api.tossmap.com/openapi.json\">https://api.tossmap.com/openapi.json</a>.</p>"
          f"<p>Questions: <a href=\"mailto:{SUPPORT}\">{SUPPORT}</a>.</p>"
          "<h2>License</h2>"
          "<p>TossMap Data License v1.0, effective Nov 29, 2026, is published at <a href=\"/data/license/\">/data/license/</a>. "
          "The free sample and public site pages are under CC BY 4.0, with credit to TossMap (tossmap.com). "
          "Paid API and snapshot use is licensed per purchase for the buyer's own internal use and products, as described on the license page. "
          "TossMap is operated by Omni Development Partners.</p>"
          "<h2 id=\"for-agents\">For agents</h2>"
          "<pre>"
          +e(
              f"dataset: TossMap verified US household drop-off listings\n"
              f"page: {BASE}/data/\n"
              f"website_coverage_as_of: {TODAY}\n"
              f"facilities: {nfac}\n"
              f"metros: {nmetros}\n"
              f"states: {nstates}\n"
              f"materials: paint, e-waste, tires, batteries, motor oil, household chemicals\n"
              f"each_listing_has: official source URL and last-checked date\n"
              f"recheck: rolling reviews of official sources; last-checked date is updated when reviewed\n"
              f"free_sample: {BASE}/data/sample.json and {BASE}/data/sample.csv (10 listings)\n"
              f"api: https://api.tossmap.com\n"
              f"api_docs: https://api.tossmap.com/llms.txt\n"
              f"openapi: https://api.tossmap.com/openapi.json\n"
              f"payment_discovery: https://api.tossmap.com/.well-known/x402\n"
              f"mcp: https://api.tossmap.com/mcp\n"
              f"payment: x402, USDC on Base; prices are in the Data access for AI agents section on this page\n"
              f"license: {BASE}/data/license/\n"
              f"disclaimer: {disclaimer}\n"
          )+
          "</pre>"
          f"<p class=\"note\">{e(disclaimer)}</p>"
         )
    title="TossMap data: verified US drop-off listings for agents | TossMap"
    desc=(f"{nfac} official US drop-off sites in {nmetros} metros, each with a source and last-checked date. "
          "Free 10-row sample. Agents can buy access via x402 at api.tossmap.com.")
    dataset={
        "@type":"Dataset",
        "@id":BASE+"/data/#dataset",
        "name":"TossMap verified US drop-off facility dataset",
        "description":(f"Source-backed listings of {nfac} household drop-off facilities in {nmetros} US metro areas, "
                       "including addresses, hours, accepted materials, fees, eligibility notes, official source URLs and last-checked dates. "
                       +disclaimer),
        "url":BASE+"/data/",
        "license":BASE+"/data/license/",
        "creator":{"@id":ORG_ID},
        "publisher":{"@id":ORG_ID},
        "isPartOf":{"@id":BASE+"/#website"},
        "inLanguage":"en-US",
        "temporalCoverage":f"{oldest}/{newest}" if oldest and newest else TODAY,
        "spatialCoverage":{"@type":"Place","name":"United States"},
        "keywords":["household hazardous waste","paint disposal","e-waste","tires","batteries","motor oil","drop-off sites","United States"],
        "variableMeasured":[nm for _,nm,_,_ in mat_counts],
        "dateModified":newest or TODAY,
        "distribution":[
            {"@type":"DataDownload","name":"Free 10-listing sample (JSON)","encodingFormat":"application/json","contentUrl":BASE+"/data/sample.json"},
            {"@type":"DataDownload","name":"Free 10-listing sample (CSV)","encodingFormat":"text/csv","contentUrl":BASE+"/data/sample.csv"},
            {"@type":"DataDownload","name":"TossMap API","encodingFormat":"application/json","contentUrl":"https://api.tossmap.com","description":"Pay-per-call API, including GET /v1/snapshot for the full dataset and GET /v1/snapshot/{metro} for one metro. See https://api.tossmap.com/llms.txt."},
        ],
        "offers":[
            {
                "@type":"Offer",
                "name":"Full dataset snapshot",
                "price":"2.00",
                "priceCurrency":"USD",
                "description":"Full dataset snapshot via GET https://api.tossmap.com/v1/snapshot",
                "url":"https://api.tossmap.com/v1/snapshot",
                "availability":"https://schema.org/InStock",
            },
            {
                "@type":"Offer",
                "name":"One-city snapshot",
                "price":"0.25",
                "priceCurrency":"USD",
                "description":"One-city snapshot via GET https://api.tossmap.com/v1/snapshot/{metro}. Returns every listing for one metro. Metro slugs are listed at https://api.tossmap.com/v1/coverage.",
                "url":"https://api.tossmap.com/v1/snapshot/{metro}",
                "availability":"https://schema.org/InStock",
            },
        ],
    }
    webpage={"@type":"WebPage","@id":BASE+"/data/#page","url":BASE+"/data/","name":title,"description":desc,
             "isPartOf":{"@id":BASE+"/#website"},"publisher":{"@id":ORG_ID},"inLanguage":"en-US",
             "dateModified":TODAY,"mainEntity":{"@id":BASE+"/data/#dataset"}}
    page("/data/",title,desc,body,[bl,webpage,dataset],TODAY)



def write_license_page():
    """Plain-language TossMap Data License v1.0. This is not legal advice."""
    vis,bl=crumbs([("Home","/"),("Data","/data/"),("License","/data/license/")])
    contact="toolshed+tossmap@mail.grokbot.com"
    body=(vis+
          "<h1>TossMap Data License v1.0</h1>"
          "<p class=\"meta\">Effective Nov 29, 2026. Owner: Omni Development Partners, operator of TossMap. This is a plain-language license, not legal advice.</p>"
          "<p>These terms explain how you may use TossMap data. By using the free sample, the public pages on tossmap.com, or paid API or snapshot data, you agree to this license.</p>"
          "<h2>1. Free sample and public site pages</h2>"
          "<p>The free 10-listing sample (including the JSON and CSV files at /data/sample.json and /data/sample.csv) and the public pages on tossmap.com are licensed under the "
          "<a href=\"https://creativecommons.org/licenses/by/4.0/\">Creative Commons Attribution 4.0 International (CC BY 4.0)</a> license. "
          "You may share and adapt that material, including for commercial use, if you give credit to TossMap (tossmap.com) and note any changes you make. The CC BY 4.0 deed and legal code are published by Creative Commons.</p>"
          "<h2>2. Paid API and snapshot data</h2>"
          "<p>Data you obtain through TossMap's paid API or the full dataset snapshot is licensed per purchase to you, the buyer. You may use it for your own internal purposes and in your own products, including showing results to your end users, as long as you give attribution to TossMap (tossmap.com).</p>"
          "<p>You may not resell, redistribute, or republish the paid API or snapshot data as a standalone or bulk dataset, or as a competing directory.</p>"
          "<h2>3. AI training and AI agent use</h2>"
          "<p>AI training and AI agent use are allowed under the same rules: the free sample and public pages follow CC BY 4.0, and paid API or snapshot data may be used in your own systems and products, including by AI agents, but may not be resold, redistributed, or republished as a standalone or bulk dataset or as a competing directory.</p>"
          "<h2>4. No guarantee; confirm with the operator</h2>"
          "<p>The data is provided as-is. TossMap does not operate the listed facilities and does not guarantee that a facility will accept any item, be open at the listed hours, or charge the listed fees. Hours, fees and accepted materials can change after the last-checked date. You should confirm with the operator before driving or relying on a listing. To the extent the law allows, Omni Development Partners and TossMap are not liable for losses that come from using this data, including a trip to a facility that does not accept your items.</p>"
          "<h2>5. Source facts</h2>"
          "<p>Facts in each listing come from official government and facility-operator sources. Those source facts belong to those sources. TossMap's compilation, structured answers, last-checked dates and presentation are licensed as described above. A listing is not an official statement by the source agency.</p>"
          "<h2>6. Contact</h2>"
          f"<p>Questions about this license: <a href=\"mailto:{contact}\">{contact}</a>.</p>"
         )
    title="TossMap Data License v1.0 (Nov 29, 2026) | TossMap"
    desc="TossMap Data License v1.0: sample and public pages are CC BY 4.0; paid API and snapshot data is licensed per purchase for your own use, not resale as a dataset."
    webpage={"@type":"WebPage","@id":BASE+"/data/license/#page","url":BASE+"/data/license/","name":"TossMap Data License v1.0",
             "description":desc,"isPartOf":{"@id":BASE+"/#website"},"publisher":{"@id":ORG_ID},"inLanguage":"en-US",
             "dateModified":"2026-11-29","license":BASE+"/data/license/"}
    page("/data/license/",title,desc,body,[bl,webpage],"2026-11-29")

write_data_page()
write_license_page()

# This is a queue, not an automatic indexing submission. Request in small daily batches.
priority=["Richmond","Philadelphia","Dallas","San Antonio","Atlanta","Boston","Cleveland","Louisville","New York","Los Angeles","Houston","Phoenix","Chicago"]
facility_queue=[]
for m in sorted(D,key=lambda x:(priority.index(x["city"]) if x["city"] in priority else len(priority),-len(x["facilities"]),x["city"])):
    for f in m["facilities"]:
        facility_page(f,m)
        facility_queue.append(BASE+fpath(f,m))
open("data/facility-indexing-queue.txt","w").write("\n".join(facility_queue)+"\n")

write_llms(matidx)
write_llms_full()
write_robots()
write_indexnow_key()
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>" for u,d in urls)+"</urlset>\n")
print(len(urls),"pages;",len(states),"states;",n,"facilities")
open(f"{OUT}/CNAME","w").write("tossmap.com\n"); open(f"{OUT}/.nojekyll","w").write("")
for _name in ("favicon.ico","favicon-32.png","apple-touch-icon.png"):
    shutil.copyfile(f"assets/{_name}", f"{OUT}/{_name}")
