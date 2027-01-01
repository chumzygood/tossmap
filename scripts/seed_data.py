"""Seed data: every entry verified against the cited official source on its `checked` date."""
import json
HHW="Household hazardous waste (paint, chemicals, pesticides, automotive fluids, batteries, bulbs)"
def F(name,address,hours,source,accepts=HHW,fees="",notes="",checked="2026-11-02"):
    return dict(name=name,address=address,hours=hours,accepts=accepts,fees=fees,notes=notes,source=source,checked=checked)
M=[]
def metro(city,state,st,facs,note=""):
    M.append(dict(city=city,state=state,st=st,facilities=facs,note=note))
NYC="https://www.nyc.gov/site/dsny/what-we-do/programs/special-waste-drop-off.page"
nyacc="Aerosols, batteries, e-waste, vapes, fluorescent bulbs/CFLs, motor oil (10 qt), oil filters (2), paint (5 gal), passenger tires (4), mercury devices (2)"
metro("New York","New York","NY",[F(f"DSNY Special Waste Drop-Off – {b}",a,"Tue–Sat 9am–3pm",NYC,nyacc,"Free","NYC residents only; proof of residency required") for b,a in [("Bronx","Farragut St & East River, Hunts Point, Bronx, NY"),("Brooklyn","459 North Henry St, Greenpoint, Brooklyn, NY"),("Manhattan","74 Pike Slip, New York, NY"),("Queens","30th Ave between 120th & 122nd St, College Point, Queens, NY"),("Staten Island","Fresh Kills, off Muldoon Ave exit of West Shore Expwy, Staten Island, NY")]])
LA="https://sanitation.lacity.gov/programs/safe-centers-and-household-hazardous-waste"
laacc="Motor oil & filters, paint & solvents, e-waste, cleaners, batteries, fluorescent bulbs, sharps, unused medicine (no tires)"
metro("Los Angeles","California","CA",[F(n,a,"Sat–Sun 9am–3pm",LA,laacc,"Free") for n,a in [("S.A.F.E. Center – Nicole Bernson","10241 N Balboa Blvd, Northridge, CA 91325"),("S.A.F.E. Center – Gaffey St","1400 N Gaffey St, San Pedro, CA 90731"),("S.A.F.E. Center – Hyperion","7660 W Imperial Hwy, Gate B, Playa del Rey, CA 90293"),("S.A.F.E. Center – Randall St","11025 Randall St, Sun Valley, CA 91352"),("S.A.F.E. Center – Washington Blvd","2649 E Washington Blvd, Los Angeles, CA 90021")]]+[F("UCLA S.A.F.E. Collection Center","550 Charles E Young Dr, Los Angeles, CA","Fri, Sat & first Sun 9am–3pm","https://ehs.ucla.edu/safe-collection-center-operations-ucla",laacc,"Free")],"LA-Glendale S.A.F.E. Center (4600 Colorado Blvd) is listed by the city as temporarily closed.")
metro("Chicago","Illinois","IL",[F("Household Chemicals & Computer Recycling Facility","1150 N North Branch St, Chicago, IL 60642","Tue 7am–12pm; Thu 2–7pm; 1st Sat 8am–3pm","https://www.chicago.gov/hccrf/","Chemicals, oil-based paint, solvents, CFLs, computers & electronics, cell phones (no latex paint)","Free")])
H="https://houstontx.gov/solidwaste/esc"
metro("Houston","Texas","TX",[F("Environmental Service Center – South","11500 S Post Oak Rd, Houston, TX 77035","Tue, Wed, Fri, Sat 8am–5pm",H,notes="Texas ID or City utility bill required"),F("Environmental Service Center – North","5614 Neches St, Houston, TX 77026","2nd Thursday 9am–3pm",H,notes="Texas ID or City utility bill required")]+[F(f"Residential Drop-Off Center – {n}",a,"Tue–Sat 9am–6pm","https://houstontx.gov/solidwaste/depository","Passenger tires (5 per visit, 10 per month), used motor oil (5 qt), aerosol cans, bulk items, appliances, mattresses, recyclables (no paint, chemicals, TVs or truck tires)","Free","Houston residents; Texas ID or City utility bill/lease; up to 4 visits per month",checked="2026-11-03") for n,a in [("North","9003 N Main, Houston, TX 77022"),("Northwest","14400 Sommermeyer, Houston, TX 77041"),("Northeast","5565 Kirkpatrick, Houston, TX 77028"),("Southeast","2240 Central Street, Houston, TX 77017"),("South","5100 Sunbeam, Houston, TX 77033"),("Southwest","10785 SW Freeway, Houston, TX 77074")]])
PHX="https://www.phoenix.gov/administration/departments/publicworks/about-us/transfer-stations.html"
phxacc="Passenger car tires (5 per year, rims removed; no off-road, semi or motorcycle tires), appliances, CRT and non-CRT TVs (2 CRTs/month free), household trash"
metro("Phoenix","Arizona","AZ",[F(n,a,"Mon–Fri 5:30am–5pm; Sat 6am–3pm; closed Sun & city holidays (closed Wed Nov 11, 2026)",PHX,phxacc,"Residents: one load up to 1 ton/month free with city services bill + matching photo ID; otherwise $55/ton ($40 min); extra CRTs $20 each","Household hazardous waste is prohibited",checked="2026-11-04") for n,a in [("North Gateway Transfer Station","30205 N. Black Canyon Hwy., Phoenix, AZ 85085"),("27th Avenue Transfer Station","3060 S. 27th Ave., Phoenix, AZ 85009")]],"Phoenix has no public HHW drop-off; residential customers get one at-home HHW collection per year. The 27th Ave Transfer Station does not accept HHW. Source: https://www.phoenix.gov/administration/departments/publicworks/residential-trash-recycling/household-hazardous-waste-collection.html")
metro("Philadelphia","Pennsylvania","PA",[],"Philadelphia HHW is event-only. The last 2026 event was Sat Nov 7, 2026 (Port Richmond, 3901 N Delaware Ave); no remaining 2026 dates. Watch the city page for 2027 dates. Electronics are not accepted at HHW events — take them to a Sanitation Convenience Center. Source: https://www.phila.gov/services/trash-recycling-city-upkeep/dispose-of-household-hazardous-waste/")
SAB="https://www.sa.gov/Directory/Departments/SWMD/Brush-Bulky/Bulky-Drop-Off"
metro("San Antonio","Texas","TX",[F("Household Hazardous Waste Drop-Off Center","7030 Culebra Rd, San Antonio, TX 78238","Tue–Fri 8am–5pm; Sat 8am–noon","https://www.sa.gov/Directory/Departments/SWMD/HHW",notes="Bring CPS Energy bill showing Environmental Fee + photo ID")]+[F(f"Bulky Waste Collection Center – {n}",a,"Tue–Fri 8am–5pm; Sat 8am–4pm",SAB,"Car tires (6 or fewer, no rims), large appliances, furniture, mattresses, carpeting, auto parts, water heaters & AC units, construction material (1 cu yd or less)","Free with City environmental fee","Residential customers only; bring a recent CPS Energy bill + photo ID; no household trash or hazardous material",checked="2026-11-05") for n,a in [("Bitters","1800 Wurzbach Parkway, San Antonio, TX 78216"),("Frio City Road","1531 Frio City Road, San Antonio, TX 78226"),("Culebra","7030 Culebra Road, San Antonio, TX 78238"),("Rigsby Road","2755 Rigsby Road, San Antonio, TX 78222")]],"Next Free Landfill Day: Sat Nov 14, 2026, 8am–1pm at Republic Services Landfill (7000 IH 10 E) and Waste Management Landfill (8611 Covel Rd); tires limit 6 passenger car tires per household (re-verified 2026-11-09). Source: https://www.sa.gov/Directory/Departments/SWMD/Garbage/Landfill")
metro("San Diego","California","CA",[F("HHW Transfer Facility (Miramar Landfill)","5161 Convoy St, San Diego, CA 92111","Wed & Sat 9am–3pm, by appointment","https://www.sandiego.gov/environmental-services/ep/hazardous",fees="Free for City residents",notes="Appointment required")])
metro("Dallas","Texas","TX",[F("Dallas County Home Chemical Collection Center","11234 Plano Rd, Dallas, TX 75243","Tue 9am–7:30pm; Wed–Thu 8:30am–5pm; 2nd & 4th Sat 9am–3pm","https://www.dallascounty.org/departments/consolidated-services/hhw/",notes="Residents of participating cities; 214-553-1765")])
metro("Austin","Texas","TX",[F("Recycle & Reuse Drop-off Center","2514 Business Center Dr, Austin, TX 78744","By appointment (hours not published)","https://www.austintexas.gov/resource-recovery/locations/recycle-and-reuse-drop-center",notes="Appointment required")])
metro("Jacksonville","Florida","FL",[F("Household Hazardous Waste Facility","2675 Commonwealth Ave, Jacksonville, FL 32254","Tue–Sat 8am–5pm","https://www.jacksonville.gov/departments/office-of-administrative-services/solid-waste/disposal-operations/household-hazardous-wastes-(hhw)","Paint, motor oil, batteries, fluorescent/CFL bulbs, aerosols, fertilizers, photo chemicals, drain cleaners, fuels, fireworks, household e-waste",notes="Paint/oil limit 27 gal each per 30 days; CRT TVs/monitors max 3; 904-387-8847")])
FWD="https://www.fortworthtexas.gov/departments/environmental-services/solidwaste/dropoff"
metro("Fort Worth","Texas","TX",[F("Environmental Collection Center","6400 Bridge St, Fort Worth, TX 76112","Thu–Fri 11am–7pm; Sat 9am–3pm","https://www.fortworthtexas.gov/departments/environmental-services/solidwaste/environmental-collection-center/environmental-collection-center","Automotive fluids, batteries, cleaners/chemicals, paint, lawn & pool chemicals, bulbs, cooking oil")]+[F(f"{n} Drop-Off Station",a,"Tue–Fri 8am–5pm; Sat 8am–noon; closed Sun–Mon and city holidays (incl. Thanksgiving and the day after)",FWD,"Passenger tires (4 per household every 6 months, rims separated), computers & TVs (2 every 6 months), household chemicals incl. paint and motor oil (20 gal every 3 months), all batteries, light bulbs, appliances, bulky trash, recycling","Free for residents","Fort Worth residents with a City solid waste account: bring a water bill (within 6 months) + matching driver's license; apartment residents may bring recycling and HHW with a driver's license",checked="2026-11-05") for n,a in [("Brennan","2400 Brennan Ave, Fort Worth, TX"),("Southeast","5150 Martin Luther King Fwy, Fort Worth, TX"),("Old Hemphill Road","6260 Old Hemphill Rd, Fort Worth, TX"),("Hillshire (North Service Center)","301 Hillshire Dr, Fort Worth, TX")]])
metro("Columbus","Ohio","OH",[F("SWACO Household Hazardous Waste Drop-Off","645 E 8th Ave, Columbus, OH 43201","Mon–Fri 9am–5pm; 1st Sat 9am–2pm","https://www.swaco.org/diversion/residents/household-hazardous-waste/",notes="614-294-1300; closed holidays")])
MK="https://wipeoutwaste.mecknc.gov/where-can-i-recycle"
metro("Charlotte","North Carolina","NC",[F(n,a,"Mon–Sat 7am–4pm",MK,notes="Mecklenburg residents; no business HHW; tell staff you have hazardous materials") for n,a in [("Compost Central Disposal & Recycling Center","140 Valleydale Rd, Charlotte, NC 28214"),("Foxhole Disposal & Recycling Center","17131 Lancaster Hwy, Charlotte, NC 28277"),("Hickory Grove Disposal & Recycling Center","8007 Pence Rd, Charlotte, NC 28215"),("North Mecklenburg Disposal & Recycling Center","12300 Statesville Rd, Huntersville, NC 28078")]])
KC="https://kingcounty.gov/en/dept/dnrp/waste-services/hazardous-waste-program/household/disposal-facilities"
metro("Seattle","Washington","WA",[F("North Seattle HHW Facility","12550 Stone Ave N, Seattle, WA 98133","Sun–Tue 9am–5pm",KC,fees="Free",notes="King County residents; no appointment"),F("South Seattle HHW Facility","8100 2nd Ave S, Seattle, WA 98108","Thu–Sat 9am–5pm",KC,fees="Free",notes="King County residents; no appointment")])
metro("Denver","Colorado","CO",[F("Rooney Road Recycling Center","151 S Rooney Rd, Golden, CO 80401","Wed & Sat 8am–2pm, by appointment","https://www.rooneyroadrecycling.org/",notes="Appointment required")],"Denver's own program is at-your-door pickup ($15, once per year; 1-800-449-7587). Source: https://denvergov.org/My-Property/Recycle-Compost-Trash/Recycle/Household-Hazardous-Waste/Household-Hazardous-Waste-At-Your-Door-Collection")
IN="https://www.indy.gov/activity/hazardous-waste-dropoff-sites"
metro("Indianapolis","Indiana","IN",[F("ToxDrop – Traders Point Collection Facility","7550 N Lafayette Rd, Indianapolis, IN","1st Sat 9am–2pm",IN,HHW+"; electronics","Free for Marion County residents"),F("ToxDrop – Perry Township Government Center","4925 S Shelby St, Indianapolis, IN","2nd & 4th Sat 9am–2pm",IN,HHW+"; electronics","Free for Marion County residents")])
metro("San Francisco","California","CA",[F("Recology SF Household Hazardous Waste Facility","501 Tunnel Ave, San Francisco, CA","Thu–Sat 8am–4pm","https://www.recology.com/recology-san-francisco/hazardous-waste/",notes="SF residents only; proof of residency")])
PM="https://www.oregonmetro.gov/waste-disposal-and-prevention/need-get-rid-something/household-hazardous-waste"
metro("Portland","Oregon","OR",[F("Metro Central Hazardous Waste","6161 NW 61st Ave, Portland, OR 97210","Mon–Sat 9am–4pm",PM,fees="Free for households (up to 35 gal/visit)"),F("Metro South Hazardous Waste","2001 Washington St, Oregon City, OR 97045","Daily 9am–4pm",PM,fees="Free for households (up to 35 gal/visit)")])
NS="https://www.nashville.gov/departments/waste-services/convenience-centers/household-hazardous-waste"
metro("Nashville","Tennessee","TN",[F(n,a,"Tue–Sat 8:30am–4:30pm",NS,fees="Free",notes="Davidson County residents; TN driver's license; 15 gal or 100 lb/month") for n,a in [("East Convenience Center","943A Doctor Richard G. Adams Dr, Nashville, TN 37207"),("Ezell Pike Convenience Center","3254 Ezell Pike, Nashville, TN 37211")]])
metro("Washington","District of Columbia","DC",[F("Fort Totten Transfer Station (tires)","4900 John McCormack Rd NE, Washington, DC 20011","Tue–Fri 10am–2pm; Sat 7am–2pm; closed Mon & District holidays","https://dpw.dc.gov/specialwaste",accepts="Passenger tires (up to 4); bulk trash, recycling, yard waste and appliances during regular hours",fees="Free for DC residents",notes="DC residents only; proof of residency required. HHW and electronics are NOT accepted here — use Special Waste Collection Events.",checked="2026-11-09"),F("DPW Special Waste Collection Event – RFK Stadium Lot 8","2500 Independence Ave SE, Washington, DC 20003","Event: Sat Nov 14, 2026, 8am–2pm (registration required; no entry after 2pm)","https://dpw.dc.gov/specialwaste",accepts="HHW (paints, chemicals, batteries, CFLs, motor oil, auto fluids, propane ≤20 lb); e-waste (computers, TVs, phones, printers, monitors); document shredding (up to 5 boxes)",fees="Free",notes="DC residents only; register in advance on Eventbrite; bring proof of residency and registration. Next listed event after this: Sat Dec 12, 2026, also at RFK Lot 8.",checked="2026-11-09")],"No permanent HHW or e-cycling drop-off. Fort Totten takes up to 4 tires during regular hours. HHW and electronics are collected at registered DPW Special Waste Collection Events. Source: https://dpw.dc.gov/specialwaste")
metro("Boston","Massachusetts","MA",[F("Zero Waste Day Drop-Off – Millennium Park","315 Gardner St, West Roxbury, MA 02132","Event: Sat Nov 21, 2026, 8:30am–noon","https://www.boston.gov/departments/public-works/zero-waste-day","Hazardous chemicals (20 gal limit), oil-based paint, rechargeable/lithium batteries, electronics (computers, phones, TVs, printers), fluorescent bulbs/mercury items, car & bike tires (8 each), car batteries, propane tanks, fire extinguishers","Free","Boston residents only; photo ID, utility bill or lease. Rescheduled from Sept 26. Do not arrive before 8:30am; no entry after noon.",checked="2026-11-09")])
RS="https://www.republicservices.com/municipality/southern-nevada/service-information"
metro("Las Vegas","Nevada","NV",[F("Republic Services HHW – North Las Vegas","333 W Gowan Rd (Gate B), North Las Vegas, NV 89032","Wed–Sat 9am–1pm on scheduled dates",RS,notes="Sites rotate; check 2026 HHW calendar"),F("Republic Services HHW – Henderson","560 Cape Horn Dr, Henderson, NV 89011","Wed–Sat 9am–1pm on scheduled dates",RS,notes="Sites rotate; check 2026 HHW calendar")])
metro("Atlanta","Georgia","GA",[F("CHaRM – Center for Hard to Recycle Materials","1110 Hill St SE, Atlanta, GA 30315","Tue & Thu 9am–2pm; Sat 8am–2pm, by appointment","https://livethrive.org/charm/location/","Household chemicals, paint, electronics, appliances, tires, mattresses, glass, metals, Styrofoam and more","Fees vary by item","Appointment only; 404-600-6386")])
HN="https://www.hennepincounty.gov/services/environment/hazardous-waste-households/drop-off-household-hazardous-waste-recycling"
metro("Minneapolis","Minnesota","MN",[F("Hennepin County Drop-off – Brooklyn Park","8100 Jefferson Hwy, Brooklyn Park, MN","Tue–Sat 9am–5pm",HN),F("Hennepin County Drop-off – Bloomington","1400 W 96th St, Bloomington, MN","Tue–Sat 9am–5pm",HN)])
MD="https://www.miamidade.gov/global/service.page?Mduid_service=ser1464798615648535"
metro("Miami","Florida","FL",[F("Home Chemical Collection Center – West Dade","8801 NW 58th St, Doral, FL 33178","Wed–Sun 9am–5pm",MD,notes="Residential only; no appointment"),F("Home Chemical Collection Center – South Dade","23707 SW 97th Ave, Gate B, Homestead, FL 33032","Wed–Sun 9am–5pm",MD,notes="Residential only; no appointment")])
metro("Tampa","Florida","FL",[F("Sheldon Road HHW Collection Center","9805 Sheldon Rd, Tampa, FL 33635","1st Sat 8am–2pm","https://hcfl.gov/locations/sheldon-road-household-hazardous-collection-center",notes="Photo ID with Hillsborough address"),F("South County HHW Collection","13000 US Hwy 41, Gibsonton, FL","2nd Sat 8am–2pm","https://hcfl.gov/residents/property-owners-and-renters/trash-and-recycling/discarding-household-hazardous-waste"),F("Hillsborough Heights HHW Collection Site","6209 County Road 579, Seffner, FL","3rd Sat 8am–2pm","https://hcfl.gov/locations/hillsborough-heights-household-hazardous-waste-collection-site")])
metro("Orlando","Florida","FL",[F("Porter Transfer Station HHW","1326 Good Homes Rd, Orlando, FL 32818","Mon–Sat 8am–5pm","https://www.orangecountyfl.net/watergarbagerecycling/householdhazardouswaste.aspx",fees="Free for Orange County residents",notes="Paint/chemicals max 25 gal per vehicle")])
metro("Baltimore","Maryland","MD",[F("Sisson Street Residential Recycling Center (HHW days)","2840 Sisson St, Baltimore, MD 21211","Collection days: Dec 4–5, 2026, 9am–5pm (Nov 6–7 already held)","https://www.baltimorecity.gov/publicworks/recycling-services/household-hazardous-waste-recycling",accepts="Automotive fluids, batteries, household cleaners, fungicides/herbicides, insecticides/pesticides, oil paint, thinners, pool chemicals, propane tanks, rust removers, solvents, fire extinguishers, thermometers, fluorescent bulbs",fees="Free",notes="Baltimore City residents only; materials in original labeled packaging; no commercial vehicles. 410-396-7250",checked="2026-11-09")])
metro("Sacramento","California","CA",[F("North Area Recovery Station HHW Drop-Off","4450 Roseville Rd, North Highlands, CA","Tue, Thu, Fri, Sat 8:30am–4pm","https://wmr.saccounty.gov/us/en/county-facilities/north-area-recovery-station/nars-hhw-drop-off.html")])
metro("Kansas City","Missouri","MO",[F("Household Hazardous Waste Facility","4707 Deramus Ave, Kansas City, MO 64120","Thu–Fri 9am–6pm; Sat 9am–4pm","https://www.kcwater.us/programs/hhw/",notes="No appointment under 600 lb; 816-513-8400")])
MM="https://www.mmsd.com/what-you-can-do/home-haz-mat-collection"
metro("Milwaukee","Wisconsin","WI",[F("MMSD South Drop Off Center","3879 W Lincoln Ave, Milwaukee, WI 53215","Thu–Sat 7am–3pm",MM,notes="Milwaukee County households"),F("MMSD 13th Street Drop Off","6060 S 13th St, Milwaukee, WI 53221","Tue 11am–6pm; Sat 8am–2pm",MM,notes="Milwaukee County households")])
metro("Oklahoma City","Oklahoma","OK",[F("Household Hazardous Waste Collection Center","1621 S Portland Ave, Oklahoma City, OK 73108","Tue–Fri 9:30am–6pm; Sat 8:30–11:30am","https://www.okc.gov/Services/Water-Trash-Recycling/Household-Hazardous-Waste-Collection-Center",notes="405-682-7038")])
metro("Louisville","Kentucky","KY",[F("Haz Bin","7501 Grade Ln, Louisville, KY 40219","Tue–Sat 9:30am–4pm","https://louisvilleky.gov/government/public-works/services/hazardous-materials-disposal-haz-bin")])
metro("Memphis","Tennessee","TN",[F("Shelby County HHW Facility","6305 Haley Rd, Memphis, TN 38134","Tue, Thu, Sat 8am–1pm","https://www.shelbycountytn.gov/439/Household-Hazardous-Waste",notes="Shelby County residents; 901-222-7729")])
metro("Albuquerque","New Mexico","NM",[F("HHW Collection Center (Safety-Kleen)","2720 Girard Blvd NE, Albuquerque, NM 87107","Mon, Wed, Fri 8am–2pm; Sat 8am–3pm","https://www.cabq.gov/solidwaste/hazardous-waste/household-hazardous-waste",fees="Free for City/Bernalillo County residents",notes="505-884-2277")])
metro("Tucson","Arizona","AZ",[F("Los Reales Sustainability Campus HHW","5300 E Los Reales Rd, Tucson, AZ 85756","Thu–Sat 7am–2pm (closed 2nd Sat except summer)","https://www.tucsonaz.gov/Departments/Environmental-Services/Household-Hazardous-Waste",fees="Free for Tucson residents; $15 for listed nearby residents",notes="Proof of residency")])
WK="https://www.wake.gov/departments-government/waste-recycling/facilities/household-hazardous-waste-facilities/"
metro("Raleigh","North Carolina","NC",[F("North Wake HHW Facility","9037 Deponie Dr, Raleigh, NC 27614","Sat 8am–4pm",WK+"north-wake-household-hazardous-waste-facility",notes="Wake County residents"),F("South Wake HHW Facility","6150 Old Smithfield Rd, Apex, NC 27539","Mon–Sat 8am–4pm",WK+"south-wake-household-hazardous-waste-facility",notes="Wake County residents"),F("East Wake HHW Facility","5051 Wendell Blvd, Wendell, NC 27591","Sat–Sun 8am–4pm",WK+"east-wake-household-hazardous-waste-facility",notes="Wake County residents")])
SL="https://www.saltlakecounty.gov/health/household-hazardous-waste/"
metro("Salt Lake City","Utah","UT",[F("Salt Lake County HHW Collection Center","8805 S 700 W, Sandy, UT 84070","Mon–Sat 7am–5pm",SL),F("Trans-Jordan Landfill HHW","10473 S Bacchus Hwy, South Jordan, UT","Mon–Sat 8am–5pm",SL),F("Salt Lake Valley Landfill HHW","6030 W California Ave, Salt Lake City, UT","Mon, Fri, Sat 7am–5pm",SL)])
metro("Omaha","Nebraska","NE",[F("Under The Sink","4001 S 120th St, Omaha, NE 68137","Wed 9am–4:45pm; Thu 9am–6:15pm; Fri 9am–4:45pm; Sat by appointment","https://www.underthesink.org/drop-off-info/location-hours/",notes="402-444-7465")])
metro("San Jose","California","CA",[F("Santa Clara County HHW – San Jose","1608 Las Plumas Ave, San Jose, CA 95133","Thu–Sat, by appointment","https://hhw.santaclaracounty.gov/drop-household-waste",fees="Free",notes="Appointment + proof of residency; (408) 299-7300",checked="2026-11-30")])
ST="https://www.hhwstl.com/locations"
metro("St. Louis","Missouri","MO",[F("St. Louis County HHW – South","291 E Hoffmeister Ave, St. Louis, MO 63125","Thu–Fri 8:30am–12pm & 1–5:30pm; select Sats",ST,notes="Reservation + proof of address"),F("St. Louis County HHW – North","4100 Seven Hills Dr, Florissant, MO 63033","Wed 8:30am–12pm & 1–5:30pm; select Sats",ST,notes="Reservation + proof of address")])
metro("Detroit","Michigan","MI",[F("ERG Environmental Services (Wayne County HHW)","13040 Merriman Rd, Livonia, MI 48150","Mon–Fri 9am–5pm","https://www.waynecountymi.gov/Government/Departments/Environmental-Services/Land-Resource-Management",fees="Free with Wayne County voucher (limited)")])
metro("Tulsa","Oklahoma","OK",[F("Household Pollutant Collection Facility","4502 S Galveston Ave, Tulsa, OK 74107","Wed & Sat 8–11:30am, noon–4:30pm","https://www.cityoftulsa.org/government/departments/public-works/household-pollutant-collection-facility/")])
RV="https://rcwaste.org/household-hazardous-waste"
metro("Riverside","California","CA",[F("Agua Mansa Permanent HHW Facility","1780 Agua Mansa Rd, Jurupa Valley, CA","Sat 9am–2pm","https://rcwaste.org/agua-mansa-permanent-hhw-facility"),F("Lake Elsinore HHW Facility","512 N Langstaff St, Lake Elsinore, CA","Sat; Oct–May 9am–2pm, Jun–Sep 7am–noon",RV),F("Palm Springs HHW Facility","1100 Vella Rd, Palm Springs, CA","Sat; Oct–May 9am–2pm, Jun–Sep 7am–noon",RV)])
metro("Virginia Beach","Virginia","VA",[F("Landfill & Resource Recovery Center HHW","1989 Jake Sears Rd, Virginia Beach, VA 23455","Tue–Sat 7am–4:30pm","https://pw.virginiabeach.gov/trash-recycling/landfill-and-rrc/household-hazardous-waste",notes="Proof of residency; 5 gal liquid or 75 lb per visit")])
metro("Pittsburgh","Pennsylvania","PA",[F("Noble Environmental HHW & Electronics Drop-off","3001 Railroad St, Pittsburgh, PA 15201","By appointment","https://www.pittsburghpa.gov/Resident-Services/Trash-Recycling/Drop-Off-Info-Additional-Resources/Electronic-Waste-and-Household-Hazardous-Waste-Disposal",HHW+"; electronics",notes="Appointment required")])
metro("Fresno","California","CA",[F("Environmental Compliance Center","1327 W Dan Ronquillo Dr, Fresno, CA 93706","Thu–Sat 9am–3pm","https://cleanupfresnocounty.com/drop-off-locations/",fees="Free",notes="(559) 600-4259")])
EP="https://www.elpasotexas.gov/environmental-services/collection-stations/"
metro("El Paso","Texas","TX",[F(f"Citizen Collection Station – {n}",a,"Tue–Sat 8am–4pm",EP,notes="Pass, current water bill and matching ID; 915-212-6000") for n,a in [("Northeast","4501 Hondo Pass Dr, El Paso, TX"),("Central","2492 Harrison Ave, El Paso, TX"),("Westside","121 Atlantic Rd, El Paso, TX"),("Mission Valley","1034 Pendale Rd, El Paso, TX"),("Eastside","3500 Confederate Dr, El Paso, TX")]])
metro("Cincinnati","Ohio","OH",[F("Cincinnati Recycling & Reuse Hub","911 Evans Street, Cincinnati, OH 45204","Tue 10am–2pm; Thu 12–6pm; Sat 10am–2pm (closed Nov 26–28 and Dec 22–Jan 1)","https://www.cincinnatirecyclingandreusehub.org/accepted-items",accepts="E-waste (computers, laptops, phones, printers, speakers, home entertainment, mixed electronics); TVs and monitors; car and bike tires (on or off rim) and bike inner tubes; batteries; lightbulbs (LED, CFL, tube)",fees="Electronics: small amounts free, car trunk $10 / SUV $15; TVs $5–$40; car tire off-rim $10 / on-rim $25; bike tire $5–$10",notes="Park on Woodrow Street (rear of building). Listed in Hamilton County Resource outlets directory. Household chemical HHW is NOT accepted here — county HHW is event-based.",checked="2026-11-09")],"Hamilton County's HHW chemical program is event-based with registration; no permanent public HHW site. Year-round tires and e-waste: Cincinnati Recycling & Reuse Hub. Source: https://hamiltoncountyresource.org/recycling_guide/hazardous_products.php")
CLE="https://www.clevelandohio.gov/city-hall/departments/public-works/divisions/waste/waste"
metro("Cleveland","Ohio","OH",[F("Carr Center (Division of Waste)","5600 Carnegie Ave., Cleveland, OH 44103","Recycling, shredding & computer/cell-phone disposal: Mon–Fri 9am–3pm. HHW: first Friday of each month only, 9am–3pm (next: Fri Dec 4, 2026)",CLE,accepts="E-waste: computers and cell phones (Mon–Fri; no TVs). HHW on first Fridays only: oil, cleaners, solvents, pesticides, household chemicals (latex paint not accepted)",fees="Free",notes="City of Cleveland residents only",checked="2026-11-09"),F("Ridge Road Transfer Station","3727 Ridge Rd., Cleveland, OH 44144","Recycling: Mon–Sat 9am–3pm. Regular waste disposal: Sat 9am–3pm. HHW: first Friday of each month only, 9am–3pm (next: Fri Dec 4, 2026). Bulky/tire drop-off for residents (limits apply)",CLE,accepts="Passenger tires without rims (residents; up to 4 free dumps/year including tires; fee beyond 4 tires); bulky waste; recycling; HHW on first Fridays only (oil, cleaners, solvents, pesticides, household chemicals; latex paint not accepted)",fees="Free for qualifying resident drop-offs; fee may apply beyond tire/dump limits",notes="City of Cleveland residents only; proof of residency required for drop-off",checked="2026-11-09")])
metro("Richmond","Virginia","VA",[F("East Richmond Road Convenience Center","3800 East Richmond Road, Richmond, VA 23223","Mon–Fri 7am–3:30pm; Sat 8:30am–2pm; closed Sun & holidays","https://www.rva.gov/public-works/trash-collection",accepts="Paints (20 gal/month/household), solvents, thinners, stains, varnish, motor oil, antifreeze, car fluids, lead-acid car batteries, cooking oil, fuels; passenger tires without rims (limit 4; no off-road or oversized)",fees="Free",notes="Richmond residents with proof of residency (license, utility bill, or registration). No pesticides, herbicides, fire extinguishers, asbestos, explosives. 804-646-4706",checked="2026-11-09"),F("Richmond Southside Transfer Station","3520 North Hopkins Road, Richmond, VA","Mon–Fri 6:30am–4:30pm; Sat 8:30am–2pm; closed Sun & holidays","https://www.rva.gov/public-works/trash-collection",accepts="Passenger tires without rims (limit 4 free; $1 each beyond 4; tractor-trailer tires $5 each); large bulk items, appliances, brush/yard waste; glass, cardboard, aluminum cans, newspapers",fees="Tires: 4 free then $1 each (passenger); tractor-trailer $5 each",notes="City residents; no commercial/contractor debris. 804-232-8488",checked="2026-11-09")])
metro("New Orleans","Louisiana","LA",[F("Recycling Drop-Off Center","2829 Elysian Fields Ave, New Orleans, LA","Saturdays 8am–1pm","https://nola.gov/recycling-drop-off/",accepts="E-waste (computers, laptops, phones, keyboards, monitors, printers, TVs limit 4, game consoles, cables, cameras); batteries (AA–D, 6V, 9V, lithium); light bulbs; tires (limit 5); glass (50 lbs); plastics #1–2; paper; cardboard; cans",fees="Free",notes="Orleans Parish residents only; businesses excluded. Household chemical HHW is annual Collection Day only (2026 was April 11).",checked="2026-11-09")])
metro("Honolulu","Hawaii","HI",[F("Kapaʻa Transfer Station","100 Kapaʻa Quarry Road, Kailua, HI","Mon–Fri 10am–6pm; Sat–Sun 7am–6pm (closed Christmas and New Year's Day)","https://www.honolulu.gov/env/ref/waste-drop-off-locations/",accepts="Household trash, bulky items, large appliances, tires, lead-acid batteries, standalone lithium/lithium-ion/NiMH/NiCad batteries, propane and helium tanks, butane, MAPP, fire extinguishers, green waste",fees="",notes="Phone (808) 768-4248. Residential drop-off rules apply.",checked="2026-11-09"),F("Kawailoa Transfer Station","62-180 Kawailoa Road, Haleiwa, HI","Daily 7am–6pm (closed Christmas and New Year's Day)","https://www.honolulu.gov/env/ref/waste-drop-off-locations/",accepts="Household trash, bulky items, large metal appliances, tires, lead-acid batteries, standalone lithium/lithium-ion/NiMH/NiCad batteries, propane and helium tanks, butane, MAPP, fire extinguishers, green waste",fees="",notes="Phone (808) 637-5511. Residential drop-off rules apply.",checked="2026-11-09")],"Household chemical HHW is appointment-only at city drop-off events (200-appointment cap). The last 2026 event (Sat Nov 7) is closed at capacity; 2027 dates TBD. Call (808) 768-3201 or email hhw@honolulu.gov. Source: https://www.honolulu.gov/env/ref/hhw-2/")
# --- Nov 10 2026 daily pass additions (each verified against cited official source on 2026-11-10) ---
def add(city,*fs):
    next(m for m in M if m["city"]==city)["facilities"].extend(fs)
D10="2026-11-10"
HEN="https://henrico.gov/services/public-use-areas-for-disposal/"
henacc="Passenger/automotive tires (tire trailer; up to 4 included in trip fee, max 6 per trip); free drop-off of used motor oil, old gasoline, antifreeze and oil-based paints & solvents; lead-acid batteries; recycling; yard waste"
henfee="$5 per trash/tire trip (includes up to 4 tires; $5 each beyond 4); HHW items (oil, gas, antifreeze, oil-based paint/solvents) free; recycling and yard waste free; $20 per refrigerant appliance"
hennote="Henrico County residents only (driver's license with Henrico address); no rental-property, vacant-lot or business waste. Closed New Year's Day, Independence Day, Thanksgiving, Christmas Eve and Christmas Day. (804) 727-8770. HHW program: https://henrico.gov/utility/solid-waste/household-hazardous-waste-disposal/"
add("Richmond",
  F("Henrico Springfield Road Public Use Area (West End)","10600 Fords Country Lane, Glen Allen, VA 23059","Daily 7:30am–7pm (closed listed holidays)",HEN,henacc,henfee,hennote,D10),
  F("Henrico Charles City Road Public Use Area (East End)","2075 Charles City Road, Henrico, VA 23231","Daily 7:30am–7pm (closed listed holidays)",HEN,henacc,henfee,hennote,D10))
JP="https://www.jeffparish.gov/1337/Drop-Off-Sites"
jpacc="Waste tires (5 per resident per day); motor oil (5 gal/day), oil filters (2/day), antifreeze (5 gal/day), gasoline (2 gal/day); lead-acid batteries; cooking oil (5 gal/day); e-waste: flat-screen TVs/monitors, computers, laptops, tablets, phones, printers, cable boxes, game consoles, networking gear, UPS units. Not accepted: CRT TVs/monitors, light bulbs, copiers, stereos, toner"
jpnote="Free self-service site for Jefferson Parish residents (driver's license or water bill required); commercial users may not drop off tires, auto fluids, e-waste or batteries. Unload items yourself. (504) 731-4612"
add("New Orleans",
  F("Jefferson Parish Metairie Drop-Off Site","400 David Drive, Metairie, LA 70003","Tue–Sun 9am–5:30pm (closed observed holidays)",JP,jpacc,"Free for residents",jpnote,D10),
  F("Jefferson Parish Marrero Drop-Off Site","6440 Lapalco Boulevard, Marrero, LA 70072","Tue–Sun 9am–5:30pm (closed observed holidays)",JP,jpacc,"Free for residents",jpnote,D10))
add("Honolulu",
  F("Keʻehi Transfer Station","606 Middle Street, Honolulu, HI","Mon–Fri 10am–6pm; Sat 7am–6pm; closed Sun, Christmas and New Year's Day","https://www.honolulu.gov/env/ref/waste-drop-off-locations/",
    "Lead-acid batteries; standalone lithium, lithium-ion, NiMH and NiCad batteries; household trash, combustible bulky items, metal items. NOT accepted: tires, large metal appliances, propane/helium/butane/MAPP tanks, fire extinguishers","",
    "Phone (808) 768-4884. For tires use Kapaʻa or Kawailoa Transfer Station.",D10))
add("Cleveland",
  F("Cuyahoga County Solid Waste District HQ (electronics drop-off bins)","4750 East 131 Street, Garfield Heights, OH 44105","Mon–Fri 8:30am–4:30pm; seasonal Special Saturdays (closed county holidays incl. Veterans Day, Thanksgiving, Christmas)","https://cuyahogarecycles.org/what_we_accept/",
    "Computer equipment, printers and peripherals; cell phones, tablets and handheld electronics (recycled by RET3 Job Corp.). NOT accepted: TVs, appliances, bulbs, batteries, smoke detectors","",
    "Open to Cuyahoga County residents; marked bins in the building vestibule; no bags or boxes; don't leave items outside after hours. (216) 443-3749",D10))
add("Louisville",
  F("Waste Reduction Center","636 Meriwether Avenue, Louisville, KY 40217 (entrance on Bland Street)","Tue–Fri 8am–12pm & 1–4:30pm; Sat 8am–3pm","https://louisvilleky.gov/government/public-works/waste-reduction-center",
    "Passenger car tires (up to 4/day free for residents); electronics (up to 3 items/day free for residents; computers, monitors, TVs, printers, phones, game systems); up to 4 large household items/day; truck tires (fee)",
    "Residents: 4 tires, 3 electronics and 4 large items per day free; business passenger tires $4 each; truck tires $10 ($25 on rims); extra electronics $0.60/lb by appointment; debit/credit only",
    "Louisville/Jefferson County residents and businesses; holidays may change hours (closed Thanksgiving Day and day after). 502-574-2796",D10))
for m in M:
    if m["city"]=="Honolulu":
        m["note"]="Household chemical HHW is appointment-only at city drop-off events (200-appointment cap). The final 2026 event was held Sat Nov 7; 2027 dates are TBD. Call (808) 768-3201 or email hhw@honolulu.gov. Source: https://www.honolulu.gov/env/ref/hhw-2/ (checked 2026-11-10)"
    if m["city"]=="San Antonio":
        m["note"]=m["note"].replace("(re-verified 2026-11-09)","(re-verified 2026-11-10). Later dates: Sat Feb 13, Apr 10 and Jul 10, 2027, 8am–1pm")
    for f in m["facilities"]:
        if m["city"] in("Washington","Boston","Baltimore") and f["checked"]=="2026-11-09" and ("Event" in f["hours"] or "Collection days" in f["hours"]):
            f["checked"]=D10
# --- Nov 11 2026 daily pass additions (each verified against cited official source on 2026-11-11) ---
D11="2026-11-11"
DAL="https://dallascityhall.com/departments/sanitation/Pages/Landfill-and-Transfer-Stations.aspx"
daltire="Tires (limit 6 per year from Dallas residents, not exceeding 25 inches in diameter); electronics (residents only)"
dalfree="Free for Dallas residents in passenger cars, station wagons, pickups and trailers under 15 ft hauling their own residential waste"
dalid="valid driver's license plus proof of Dallas residency (Dallas address on the license or a current Dallas water bill)"
add("Dallas",
  F("McCommas Bluff Landfill","5100 Youngblood Road, Dallas, TX","Mon–Fri 5am–8pm; Sat 6am–4pm; closed Sun","https://dallascityhall.com/departments/sanitation/pages/mccommas_bluff.aspx",
    daltire+"; household waste, furniture, appliances (refrigerants removed), grass clippings/brush",dalfree+"; commercial customers pay posted rates; uncovered loads $40",
    "Open to commercial and residential customers. Residents: current, valid Texas driver's license showing a Dallas address or a current Dallas water utilities bill. (214) 670-0977",D11),
  F("Northwest (Bachman) Transfer Station","9500 Harry Hines Boulevard, Dallas, TX","Mon–Sat 7am–4:30pm; closed Sun","https://dallascityhall.com/departments/sanitation/Pages/northwest_bachman.aspx",
    daltire+"; recyclables, scrap metal, household waste, grass clippings. NOT accepted: chemicals, paint and other hazardous waste; refrigerators, freezers, AC units",dalfree,
    "Open only to Dallas residents and small commercial customers; "+dalid+". (214) 670-6161",D11),
  F("Northeast (Fair Oaks) Transfer Station","7677 Fair Oaks Avenue, Dallas, TX","Temporarily closed Oct 28–Nov 15, 2026 (reopens Mon Nov 16); then Mon–Fri 7am–9am; Sat 7am–4pm; closed Sun",DAL,
    daltire+"; recyclables, scrap metal, household waste, furniture, grass clippings/brush",dalfree,
    "Dallas residents only; no commercial customers; "+dalid+". During the closure use another transfer station or McCommas Bluff Landfill. (214) 670-6126",D11),
  F("Southwest (Westmoreland) Transfer Station","4610 S. Westmoreland Road, Dallas, TX","Temporarily closed Oct 14–Nov 15, 2026 (reopens Mon Nov 16); then Mon–Fri 7am–9am; Sat 7am–4pm; closed Sun",DAL,
    daltire+"; recyclables, scrap metal, household waste, furniture, grass clippings/brush",dalfree,
    "Dallas residents only; no commercial customers; "+dalid+". During the closure use another transfer station or McCommas Bluff Landfill. (214) 670-1927",D11))
CHE="https://www.chesterfield.gov/539/Convenience-Centers"
cheacc="Tires (limit 5; oversized tires not accepted); used motor oil, antifreeze and residential oil filters (10 gal per visit); electronics and TVs (go in the trash containers for a $9 fee; recycle them at county e-cycling events instead); 1 lb and 20 lb propane tanks (limit 5); appliances; household trash; recyclables. NOT accepted: oil-based paint (county events only), fire extinguishers, propane tanks over 30 lb"
chefee="Tires $2 each off-rim, $5 each on-rim; used oil and antifreeze free; electronics/TVs $9; trash or yard debris $9 per pickup load; Freon appliances $15, other appliances $10"
chenote="Chesterfield County residents; be prepared to show ID/proof of county residency. Closed Veterans Day (Nov 11), Thanksgiving and the day after (Nov 26–27), Christmas Eve and Day; closes at noon Dec 31. Card or cash ($1–$50 bills). 804-748-1297"
add("Richmond",
  F("Chesterfield Northern Area Convenience Center","3200 Warbro Road, Midlothian, VA 23112","Daily 7am–6pm (closed listed county holidays)",CHE,cheacc,chefee,chenote,D11),
  F("Chesterfield Southern Area Convenience Center","6700 Landfill Drive, Chester, VA 23831","Daily 7am–6pm (closed listed county holidays)",CHE,cheacc,chefee,chenote,D11))
HNLCC="https://www.honolulu.gov/env/ref/waste-drop-off-locations/"
hnlacc="Passenger or light truck tires, with or without rims (limit 4 per month); household rubbish, furniture, bulky items, large metal appliances (limit 2 per month), green waste. NOT accepted: heavy truck or equipment tires"
hnlnote="Residents only (no businesses); sedans, SUVs, pickups or minivans only, no trailers; 2 loads per day. Rules: https://www.honolulu.gov/env/ref/opala2-waste-drop-off-rules-residents/"
add("Honolulu",
  F("Waipahu Convenience Center","94-071 Waipahu Depot Street, Waipahu, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 676-8878",D11),
  F("Kapolei Convenience Center","91-184 Kaomi Loop, Kapolei, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 260-2801",D11))
# Re-verified against the official page on 2026-11-11 (no listing text changed).
REVERIFIED={"DPW Special Waste Collection Event – RFK Stadium Lot 8","Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","Carr Center (Division of Waste)","Ridge Road Transfer Station","Kapaʻa Transfer Station","Kawailoa Transfer Station","Keʻehi Transfer Station"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED or f["name"].startswith("Bulky Waste Collection Center –"): f["checked"]=D11
    if m["city"]=="San Antonio": m["note"]=m["note"].replace("(re-verified 2026-11-10)","(re-verified 2026-11-11)")
# --- Nov 12 2026 daily pass additions (each verified against cited official source on 2026-11-12) ---
D12="2026-11-12"
hnlacc_nogreen=hnlacc.replace(", green waste. NOT accepted:",". No green waste at this site. NOT accepted:")
add("Honolulu",
  F("Waimānalo Convenience Center","41-241 Hihimanu Street, Waimānalo, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 259-7182",D12),
  F("Waiʻanae Convenience Center","85-572 Waiʻanae Valley Road, Waiʻanae, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 696-4203",D12),
  F("ʻEwa Beach Convenience Center","91-1000 Geiger Road, ʻEwa Beach, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 226-2996",D12),
  F("Lāʻie Convenience Center","56-020 Kamehameha Highway, Lāʻie, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc,"",hnlnote+". Phone (808) 293-8714",D12),
  F("Wahiawā Convenience Center","71-129 Wilikina Drive, Wahiawā, HI","Daily 7am–6pm (closed Christmas and New Year's Day)",HNLCC,hnlacc_nogreen,"",hnlnote+". Phone (808) 621-3648",D12))
HAN="https://www.hanovercounty.gov/225/Residential-Only-Trash-Center-Hours-and-"
hanacc="Passenger vehicle tires up to 32 in. diameter (4 per day, no fee); used oil, oil filters, antifreeze, gasoline, automobile fluids and solvents; lead-acid batteries; household trash, bulky waste (furniture, appliances), recyclables, clothing. Liquid paint is not accepted for recycling (dry it to a paste and place it in the trash); electronics go to the county's e-waste collection events (typically spring and fall)"
hanfee="No cost for residents' household trash and recyclables; up to 4 passenger tires per day without fee"
hannote="Hanover County residents only; bring ID or vehicle registration (staff may verify residency). No commercial vehicles, U-Hauls or box trucks; businesses must use the Route 301 Transfer Station. Closed New Year's Day, MLK Day, Presidents Day, Easter Sunday, Memorial Day, Juneteenth, Independence Day, Labor Day, Veterans Day, Thanksgiving and the day after, Christmas Eve and Christmas Day. Call Before You Haul: 804-365-3388. Tires/batteries/paint details: https://www.hanovercounty.gov/230/What-Can-Be-Recycled"
add("Richmond",
  F("Hanover Mechanicsville Convenience Center","7427 Verdi Lane, Mechanicsville, VA 23116","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc+"; grass, unbagged leaves and brush (up to 4 in. thick, 6 ft long; no bamboo); Goodwill donations",hanfee,hannote,D12),
  F("Hanover Courthouse Convenience Center","7234 Courtland Farm Road, Hanover, VA 23069","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc+"; grass and unbagged leaves; mattresses and box springs (limit 2 per day)",hanfee,hannote,D12),
  F("Hanover Elmont Convenience Center","11045 Lewistown Road, Ashland, VA 23005","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc+"; grass and unbagged leaves",hanfee,hannote,D12))
# Re-verified against the official page on 2026-11-12 (no listing text changed).
REVERIFIED12={"DPW Special Waste Collection Event – RFK Stadium Lot 8","Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","Kapaʻa Transfer Station","Kawailoa Transfer Station","Keʻehi Transfer Station","Waipahu Convenience Center","Kapolei Convenience Center","Chesterfield Northern Area Convenience Center","Chesterfield Southern Area Convenience Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED12 or f["name"].startswith("Bulky Waste Collection Center –"): f["checked"]=D12
    if m["city"]=="San Antonio": m["note"]=m["note"].replace("(re-verified 2026-11-11)","(re-verified 2026-11-12)")
# --- Nov 13 2026 daily pass additions (each verified against cited official source on 2026-11-13) ---
D13="2026-11-13"
add("Richmond",
  F("Hanover Beaverdam Convenience Center","18400 Beaverdam Road, Beaverdam, VA 23015","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc,hanfee,hannote,D13),
  F("Hanover Doswell Convenience Center","11224 Doswell Road, Doswell, VA 23047","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc,hanfee,hannote,D13),
  F("Hanover Montpelier Convenience Center","15188 Clazemont Road, Montpelier, VA 23192","Daily 7am–7pm (closed listed county holidays)",HAN,hanacc+"; mattresses and box springs (limit 2 per day)",hanfee,hannote,D13))
CUY="Cuyahoga County Solid Waste District HHW program (Ohio): free to all Cuyahoga County households; examples include oil- or solvent-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals and household cleaners. The District's own facility is not open to the public."
add("Cleveland",
  F("Maple Heights Service Garage (HHW drop-off)","5501 Dunham Road, Maple Heights, OH","Year-round, Mon–Fri 8am–3pm","https://cuyahogarecycles.org/recycle-in/maple-heights/household_hazardous_waste/",
    "Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint","Free (Cuyahoga County HHW program)",
    "Maple Heights residents only. "+CUY,D13),
  F("Warrensville Heights Service Garage (HHW drop-off)","19700 Miles Avenue, Warrensville Heights, OH","Year-round, Mon–Fri 8am–3pm","https://cuyahogarecycles.org/recycle-in/warrensville-heights/household_hazardous_waste/",
    "Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). Latex paint accepted","Free (Cuyahoga County HHW program)",
    "Drop-off is at the city service garage; the District says most communities accept waste only from their own residents, so call the city before going. "+CUY,D13))
add("New Orleans",
  F("Gretna Burmaster Waste Drop-Off Site","1201 Burmaster Street, Gretna, LA 70053","Tue–Sat 7:30am–4pm; closed Sun–Mon","https://www.gretnala.com/waste-drop-off-site/",
    "Bulk items: tree debris, furniture, appliances, miscellaneous trash, motor oil. NOT accepted: hazardous waste, tires, batteries, fuel, non-motor oil, electronics",
    "Free to Gretna residents; $35 gate fee for contractors and residents with small trailers (6 ft or less)",
    "Operated by the City of Gretna. Replaced Jefferson Parish's Meadowbrook Drop-Off Site (484 Wall Blvd) on Nov 3, 2026; through a parish partnership all Jefferson Parish residents may use it free for residential waste (https://www.jeffparish.gov/1337/Drop-Off-Sites). City contact 504-363-1500",D13))
NSCC="https://www.nashville.gov/departments/waste-services/convenience-centers"
add("Nashville",
  F("Omohundro Convenience Center","1019 Omohundro Pl, Nashville, TN 37210","Tue–Sat 8:30am–4:30pm (closed Metro holidays)",NSCC,
    "Electronics (free, up to 100 lb per visit); cooking grease; mattresses and box springs ($12 each, 4 per month); construction and demolition material ($20, up to 2 cu yd); 3 bags of household trash plus 1 bulk item free; recycling and compostables. Household hazardous waste and tires go to East or Ezell Pike",
    "Electronics, recycling and 3 bags + 1 bulk item free; other loads $10 under 1 cu yd or $20 per cu yd; card fee 2.8% (min $1.95); cash not accepted here",
    "Davidson County residents only; show a Tennessee driver's license with a Davidson County address. No commercial vehicles or commercial waste. Hours/locations: https://www.nashville.gov/departments/waste-services/convenience-centers/hours-and-locations",D13))
# Nashville East/Ezell: convenience-center fee table (official) adds electronics and tires; re-verified 2026-11-13.
nsx="; electronics (free, up to 100 lb per visit); tires without rims (free, 4 per month; $5 per tire with rims)"
for m in M:
    if m["city"]=="Nashville":
        for f in m["facilities"]:
            if f["name"] in ("East Convenience Center","Ezell Pike Convenience Center"):
                f["accepts"]=HHW+nsx; f["checked"]=D13
# Re-verified against the official page on 2026-11-13 (no listing text changed).
REVERIFIED13={"DPW Special Waste Collection Event – RFK Stadium Lot 8","Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","Hanover Mechanicsville Convenience Center","Hanover Courthouse Convenience Center","Hanover Elmont Convenience Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED13: f["checked"]=D13
    if m["city"]=="San Antonio": m["note"]=m["note"].replace("(re-verified 2026-11-12)","(re-verified 2026-11-13)")
# --- Nov 14 2026 daily pass additions (each verified against cited official source on 2026-11-14) ---
D14="2026-11-14"
PHL="https://www.phila.gov/services/trash-recycling-city-upkeep/find-a-sanitation-convenience-center-to-drop-off-trash-or-recycling/"
phlacc="Automotive tires (limit 4 per day); electronic waste including computers, monitors and televisions; latex or water-based paint (must be solidified with an absorbent such as kitty litter or newspaper); fluorescent light bulbs; lithium, rechargeable and lead-acid batteries; bulk items, large metal household items and appliances incl. items with refrigerants (limit 2 per day); mattresses and box springs (unwrapped); trash (up to 6 receptacles or 12 bags); recyclables; yard waste (paper bags only); Christmas trees. NOT accepted: construction debris"
phlfee="Free (Streets Department: “there is no charge to drop-off materials”)"
phlnote="Philadelphia residents only; present proof that you live in Philadelphia. Regular household items once a day, oversized items once a week. Personal or commercial vehicles under 6,000 lb total vehicle weight; commercial contractors and commercial loads not allowed. Closed City holidays. Address and phone from the City’s Recycling and Donation Finder"
add("Philadelphia",*[F(f"Sanitation Convenience Center – {n}",a,"Mon–Sat 8am–6pm (closed City holidays)",PHL,phlacc,phlfee,phlnote+f"; {ph}",D14) for n,a,ph in [
  ("Port Richmond","3901 Delaware Ave, Philadelphia, PA 19137","(215) 685-1358"),
  ("Northwest Philadelphia","320 Domino Ln, Philadelphia, PA 19128","(215) 685-2502"),
  ("Northeast Philadelphia","8401 State Rd, Philadelphia, PA 19136","(215) 685-8072"),
  ("Southwest Philadelphia","3033 S 63rd St, Philadelphia, PA 19153","(215) 685-4290"),
  ("Strawberry Mansion","2601 W Glenwood Ave, Philadelphia, PA 19121","(215) 685-3955"),
  ("West Philadelphia","5100 Grays Ave, Philadelphia, PA 19143","(215) 685-2600")]])
for m in M:
    if m["city"]=="Philadelphia":
        m["note"]=m["note"].replace("take them to a Sanitation Convenience Center.","take them to one of the six Sanitation Convenience Centers listed here.")
add("Cleveland",
  F("Lakewood Service Garage (HHW drop-off)","12920 Berea Road, Lakewood, OH","Year-round, Mon–Fri 8am–2pm; Sat 8am–12pm","https://cuyahogarecycles.org/recycle-in/lakewood/household_hazardous_waste/",
    "Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint","Free (Cuyahoga County HHW program)",
    "Lakewood residents only. "+CUY,D14),
  F("South Euclid Service Garage (HHW drop-off)","4224 Monticello Boulevard, South Euclid, OH","Year-round, Mon–Fri 8am–3pm","https://cuyahogarecycles.org/recycle-in/south-euclid/household_hazardous_waste/",
    "Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint","Free (Cuyahoga County HHW program)",
    "Drop-off is at the city service garage; the District says most communities accept waste only from their own residents, so call the city before going. "+CUY,D14))
# Re-verified against the official page on 2026-11-14 (no listing text changed).
REVERIFIED14={"DPW Special Waste Collection Event – RFK Stadium Lot 8","Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED14: f["checked"]=D14
    if m["city"]=="San Antonio": m["note"]=m["note"].replace("(re-verified 2026-11-13)","(re-verified 2026-11-14)")
# --- Nov 15 2026 daily pass additions (each verified against cited official source on 2026-11-15) ---
D15="2026-11-15"
# Do not add more Cuyahoga County community HHW service-garage listings unless the official
# CuyahogaRecycles city page describes a meaningfully distinct program (not just another garage
# with the same standard county HHW list). Existing garage listings are rewritten from official
# community-page snapshots so each page states that site’s own accepted materials.
CUYACC="Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint"
CUYCALL="the District says most communities accept waste only from their own residents, so call the city before going. "
add("Cleveland",
  F("Beachwood Public Service Center (HHW drop-off)","23355 Mercantile Road, Beachwood, OH","Year-round, Mon–Fri 7:30am–3:30pm","https://cuyahogarecycles.org/recycle-in/beachwood/household_hazardous_waste/",
    CUYACC,"Free (Cuyahoga County HHW program)","Use the west driveway of the Public Service Center; "+CUYCALL+CUY,D15),
  F("Bedford Heights Service Garage (HHW drop-off)","25401 Solon Road, Bedford Heights, OH","Year-round, Mon–Fri 8am–3pm","https://cuyahogarecycles.org/recycle-in/bedford-heights/household_hazardous_waste/",
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the city service garage; "+CUYCALL+CUY,D15),
  F("Brooklyn Service Garage (HHW drop-off)","9400 Memphis Avenue, Brooklyn, OH","Year-round, Mon–Fri 7am–2:30pm","https://cuyahogarecycles.org/recycle-in/brooklyn/household_hazardous_waste/",
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the city service garage; "+CUYCALL+CUY,D15),
  F("Lyndhurst Service Garage (HHW drop-off)","5301 Mayfield Road, Lyndhurst, OH","Year-round, Mon–Fri 7am–3pm; seasonal Sat–Sun 11:30am–3:30pm (April–November)","https://cuyahogarecycles.org/recycle-in/lyndhurst/household_hazardous_waste/",
    CUYACC,"Free (Cuyahoga County HHW program)","Lyndhurst residents only; proof of residency required. No businesses or commercial properties. "+CUY,D15),
  F("Solon Service Department (HHW drop-off)","6600 Cochran Road, Solon, OH","Year-round, Mon–Fri 8–11am and 12–3pm","https://cuyahogarecycles.org/recycle-in/solon/household_hazardous_waste/",
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the city service department; "+CUYCALL+CUY,D15))
BAL="https://www.baltimorecity.gov/publicworks/trash-recycling/recycle-drop-off-centers"
BALG="https://www.baltimorecity.gov/publicworks/trash-recycling/drop-off-center-guide"
balacc="Tires without rims; electronics; used motor oil (up to 5 quarts); household trash; furniture and bulk items; appliances; scrap metal; recyclables (cans, glass, plastics, paper, cardboard); bagged yard waste. NOT accepted: paint, solvents, pesticides, pool chemicals, acids, caustics, gasoline, mercury thermometers/thermostats, syringes, fire extinguishers, propane and helium tanks, batteries, fluorescent bulbs"
balfee="Free for Baltimore City residents"
balnote="Baltimore City residents with valid ID only; a resident who is not a small hauler is limited to 2 loads per day and 5 per week; passenger car, unmodified van/minivan or unmodified pickup up to 3/4 ton only (commercial vehicles, modified pickups and trailers need a Baltimore City small haulers permit). Accepted-items guide: "+BALG
add("Baltimore",
  F("Eastern Residential Recycling Center","6101 Bowley's Lane, Baltimore, MD","Mon–Sat 9am–5pm",BAL,balacc,balfee,balnote+". 410-396-9950",D15),
  F("Northwest Transfer Station (residential drop-off)","5030 Reisterstown Road, Baltimore, MD","Mon–Sat 7am–5pm",BAL,balacc,balfee+"; permitted small haulers: $20 flat fee for vehicles up to 7,000 lb gross weight, plus $3.38 per 100 lb beyond 7,000 lb (cash or credit/debit)",
    balnote+". Small haulers with a valid permit may also use this site. 410-396-2706",D15))
for m in M:
    for f in m["facilities"]:
        if f["name"]=="DPW Special Waste Collection Event – RFK Stadium Lot 8":
            f["hours"]="Event: Sat Dec 12, 2026, 8am–2pm (registration required; no entry after 2pm)"
            f["notes"]="DC residents only; register in advance on Eventbrite; bring proof of residency and registration. The Nov 14 event has been held; no later 2026–27 date is listed yet."
            f["checked"]=D15
        if f["name"] in ("North Gateway Transfer Station","27th Avenue Transfer Station"):
            f["hours"]="Mon–Fri 5:30am–5pm; Sat 6am–3pm; closed Sun & listed city holidays"; f["checked"]=D15
        if f["name"].startswith("Environmental Service Center –"):
            f["accepts"]=HHW+"; electronics (computers, monitors, printers, TVs, small electrical appliances; 5 large items per visit); tires (5 per residence, no commercial vehicle tires)"; f["checked"]=D15
    if m["city"]=="San Antonio":
        m["note"]="Next Free Landfill Day: Sat Feb 13, 2027, 8am–1pm at Republic Services Landfill (7000 IH 10 E) and Waste Management Landfill (8611 Covel Rd); tires limit 6 passenger car tires per household (re-verified 2026-11-15; the Nov 14, 2026 event has been held). Later dates: Sat Apr 10 and Jul 10, 2027, 8am–1pm. Source: https://www.sa.gov/Directory/Departments/SWMD/Garbage/Landfill"
# Re-verified against the official page on 2026-11-15 (no listing text changed).
REVERIFIED15={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","Carr Center (Division of Waste)","Ridge Road Transfer Station"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED15: f["checked"]=D15
# --- Nov 16 2026 daily pass additions (each verified against cited official source on 2026-11-16) ---
D16="2026-11-16"
CUYU="https://cuyahogarecycles.org/recycle-in/{}/household_hazardous_waste/"
add("Cleveland",
  F("Rocky River Transfer Station (HHW drop-off)","22401 Lake Road, Rocky River, OH","Year-round, Mon–Fri 7am–3pm; Sat 8am–12pm",CUYU.format("rocky-river"),
    "Household hazardous waste (oil- or solvent-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners)","Free (Cuyahoga County HHW program)",
    "Rocky River also has year-round curbside HHW collection (place items on the tree lawn on your regular trash day); "+CUYCALL+CUY,D16),
  F("Broadview Heights Service Garage (HHW drop-off)","9543 Broadview Road, Bldg. 11, Broadview Heights, OH","Year-round, Mon–Fri 7am–3pm",CUYU.format("broadview-heights"),
    CUYACC,"Free (Cuyahoga County HHW program)","Use the Oakes Road Service entrance; "+CUYCALL+CUY,D16),
  F("Olmsted Falls Service Garage (HHW drop-off)","9234 Columbia Road, Olmsted Falls, OH","Year-round, Mon–Fri 8am–4pm",CUYU.format("olmsted-falls"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the city service garage; "+CUYCALL+CUY,D16),
  F("North Royalton Service Garage (HHW drop-off)","11545 Royalton Road, North Royalton, OH","Year-round: 1st and 3rd Saturdays (May–September), 1st Saturday only (October–April), 8am–3pm",CUYU.format("north-royalton"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the city service garage; "+CUYCALL+CUY,D16),
  F("Moreland Hills Service Garage (HHW drop-off)","4350 SOM Center Road, Moreland Hills, OH","Year-round, Mon–Fri 7am–3pm",CUYU.format("moreland-hills"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the village service garage; "+CUYCALL+CUY,D16),
  F("Parma Service Garage (HHW drop-off day)","5680 Chevrolet Boulevard, Parma, OH","Event: Sat Nov 21, 2026, 8am–noon",CUYU.format("parma"),
    CUYACC,"Free (Cuyahoga County HHW program)","Parma's 2026 HHW drop-off days were March 28, October 3 and November 21 (the first two have been held); "+CUYCALL+CUY,D16))
# Re-verified against the official page on 2026-11-16 (no listing text changed).
REVERIFIED16={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED16: f["checked"]=D16
# --- Nov 17 2026 daily pass additions (each verified against cited official source on 2026-11-17) ---
D17="2026-11-17"
add("Cleveland",
  F("Brecksville Service Garage (HHW drop-off)","9023 Brecksville Road, Brecksville, OH","Year-round, Saturdays 8am–12pm",CUYU.format("brecksville"),
    CUYACC,"Free (Cuyahoga County HHW program)","Brecksville residents only. Brecksville also collects HHW curbside on regular recycling days (every other week). Service Department (440) 526-1384. "+CUY,D17),
  F("Bentleyville Service Department (HHW drop-off)","35075 Cannon Road, Bentleyville, OH","Year-round, Mon–Fri 7am–3pm",CUYU.format("bentleyville"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the village service department; "+CUYCALL+"Village/Service Department (440) 247-5055. "+CUY,D17),
  F("Hunting Valley Service Garage (HHW drop-off)","38251 Fairmount Boulevard, Hunting Valley, OH","Year-round, Mon–Fri 8am–2pm",CUYU.format("hunting-valley"),
    CUYACC,"Free (Cuyahoga County HHW program)","Hunting Valley residents only. Items must be labeled, sealed, non-leaking and in the original container. Village/Service Department (440) 247-6106. "+CUY,D17),
  F("Pepper Pike Service Garage (HHW drop-off)","28000 Shaker Boulevard, Pepper Pike, OH","Last Friday of every month, 7am–2pm",CUYU.format("pepper-pike"),
    CUYACC,"Free (Cuyahoga County HHW program)","Items must be in rigid, puncture-resistant containers with tight-fitting lids; a special pick-up can also be scheduled. "+CUYCALL+"Service Department (216) 896-6149. "+CUY,D17),
  F("Olmsted Township Service Garage (HHW drop-off)","7924 Fitch Road, Olmsted Township, OH","Year-round, first Saturday of the month (hours not stated; call ahead)",CUYU.format("olmsted-township"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the township service garage; "+CUYCALL+"Service Department (440) 235-1011. "+CUY,D17),
  F("Richmond Heights Service Garage (HHW drop-off)","26260 Chardonview Road, Richmond Heights, OH","Every Saturday in January and July, 9–11am",CUYU.format("richmond-heights"),
    CUYACC,"Free (Cuyahoga County HHW program)","Richmond Heights residents only. Next season: Saturdays in January 2027. Service Department (216) 731-7014. "+CUY,D17))
add("Richmond",
  F("Securis First Saturday Electronics Recycling (CVWMA)","8419 Glazebrook Ave, Henrico, VA","First Saturday of each month, 10am–2pm (next: Sat Dec 5, 2026)","https://cvwma.com/cvwma-locations/henrico-2/",
    "Electronics: computers, laptops, monitors and TVs (including CRTs), printers, cell phones and tablets, cables, game systems, stereos, networking gear, small household electronics, holiday lights. NOT accepted: alkaline batteries, light bulbs, mercury devices, items containing Freon, any liquids, chemicals, oils or powders",
    "Fees apply to some items (e.g. computers/laptops with hard drives $5, LCD TV $25, CRT TV $28–$35, LCD monitor $10); many items free. Credit or debit cards only (no cash or checks)",
    "Central Virginia Waste Management Authority (CVWMA) contractor Securis runs this monthly event; CVWMA says it is open to all residents of Central Virginia. Item list and fee table: https://securis.com/events/richmond-recycling-events/",D17))
# Re-verified against the official page on 2026-11-17 (no listing text changed).
REVERIFIED17={"Parma Service Garage (HHW drop-off day)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED17: f["checked"]=D17
# --- Nov 18 2026 daily pass additions (each verified against cited official source on 2026-11-18) ---
D18="2026-11-18"
add("Cleveland",
  F("Linndale Village Service Garage (HHW drop-off)","4016 W. 119 Street, Linndale, OH","Year-round, every Monday (hours not stated; call ahead)",CUYU.format("linndale"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the village service garage; "+CUYCALL+"Service Department (216) 251-6000. "+CUY,D18))
SPU="https://www.seattle.gov/utilities/your-services/collection-and-disposal/transfer-stations"
spuacc="Vehicle tires; vehicle batteries and scrap metal (recycling); household garbage and larger items; yard waste; appliances (no commercial appliances); household sharps. NOT accepted: electronics, TVs or monitors (CRTs); hazardous waste, oil paint and household chemicals; sealed drums, fuel/propane/oil tanks, compressed gas, fire extinguishers; asbestos; material over 8 ft long and over 200 lb"
spufee="Fees apply (see Seattle Public Utilities transfer station rates); cash, check, Visa or MasterCard; checks require a valid ID"
spunote="Seattle Public Utilities transfer station. Loads must be secured or may incur a fee. Opens 10am on the first Wednesday of the month. SPU directs household chemicals and other hazardous items to Household Hazardous Waste facilities. Rates, hours and accepted materials: (206) 684-8400"
add("Seattle",
  F("North Transfer Station (Seattle Public Utilities)","1350 North 34th Street, Seattle, WA 98103","Daily 8am–5:30pm (first Wednesday of the month 10am–5:30pm); closed Thanksgiving, Christmas Day, New Year's Day and July 4",SPU,spuacc,spufee,spunote,D18),
  F("South Transfer Station (Seattle Public Utilities)","130 South Kenyon Street, Seattle, WA 98108","Daily 8am–5:30pm (first Wednesday of the month 10am–5:30pm); closed Thanksgiving, Christmas Day and New Year's Day",SPU,spuacc,spufee,spunote,D18))
WMM="https://www.wake.gov/departments-government/solid-waste-management/facilities/multi-material-recycling-facilities"
wmmacc="Electronics (TVs, cell phones, computers, monitors, game consoles, stereos, microwaves, any corded device); large appliances (A/C and heating units, refrigerators, freezers, washers, dryers, water heaters); motor oil, transmission fluid, hydraulic oils, power steering fluid and antifreeze (no drums; must pour into collection tank); oil filters; cooking oil; cardboard"
wmmnote="Wake County Solid Waste Management Division recycling drop-off for businesses and residents. Closed New Year's Day, Easter Sunday, Memorial Day, Independence Day, Labor Day, Thanksgiving Day, Christmas Eve (from noon) and Christmas Day. 919-856-7400"
add("Raleigh",
  F("North Wake Multi-Material Recycling Facility","9029 Deponie Drive, Raleigh, NC 27614","Mon–Sat 8am–4pm (closed listed holidays)",WMM,wmmacc+"; scrap metal; wood pallets (limit 10)","",wmmnote,D18),
  F("South Wake Multi-Material Recycling Facility","6130 Old Smithfield Road, Apex, NC 27539","Mon–Sat 8am–4pm (closed listed holidays)",WMM,wmmacc+"; scrap metal; wood pallets (limit 10)","",wmmnote,D18),
  F("East Wake Multi-Material Recycling Facility","5051 Wendell Boulevard, Wendell, NC 27591","Sat–Sun only, 8am–4pm (closed listed holidays)",WMM,wmmacc,"",
    "Open to Wake County residents only. Scrap metal and wood pallets are taken only at North and South Wake. Closed New Year's Day, Easter Sunday, Memorial Day, Independence Day, Labor Day, Thanksgiving Day, Christmas Eve (from noon) and Christmas Day. 919-856-7400",D18))
# Dallas Fair Oaks and Westmoreland reopened; the official page (2026-11-18) shows regular hours and no closure notice.
for m in M:
    for f in m["facilities"]:
        if f["name"] in ("Northeast (Fair Oaks) Transfer Station","Southwest (Westmoreland) Transfer Station"):
            f["hours"]="Mon–Fri 7am–9am; Sat 7am–4pm; closed Sun"
            f["notes"]=f["notes"].replace(" During the closure use another transfer station or McCommas Bluff Landfill.","")
            f["checked"]=D18
# Re-verified against the official page on 2026-11-18 (no listing text changed).
REVERIFIED18={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Parma Service Garage (HHW drop-off day)","Securis First Saturday Electronics Recycling (CVWMA)",
  "North Wake HHW Facility","South Wake HHW Facility","East Wake HHW Facility"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED18: f["checked"]=D18
# --- Nov 19 2026 daily pass additions (each verified against cited official source on 2026-11-19) ---
D19="2026-11-19"
add("Cleveland",
  F("Bratenahl Village Service Garage (HHW drop-off)","57 Garfield Lane, Bratenahl, OH","Year-round, Mon–Fri 7am–3pm",CUYU.format("bratenahl-village"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the village service garage; "+CUYCALL+"Service Department (216) 681-7652. "+CUY,D19),
  F("Orange Village Service Department (HHW drop-off)","4680 Lander Road, Orange Village, OH","First Friday of every month, 7am–3pm",CUYU.format("orange-village"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the village service department; "+CUYCALL+"Service Department (440) 498-4403. "+CUY,D19))
add("Richmond",
  F("Hanover Route 301 Transfer Station","7301 Courtland Farm Road, Hanover, VA 23069","Mon–Sat 8am–4pm; closed New Year's Day, Memorial Day, Fourth of July, Labor Day, Thanksgiving, Christmas Eve and Christmas Day","https://www.hanovercounty.gov/226/Transfer-Station-commercial-and-charged-",
    "Charged commercial and residential loads: municipal solid waste; electronics; tires; grass, unbagged leaves, brush and logs/limbs up to 12 in. diameter and 6 ft long; loose construction and demolition waste (shingles, roofing, drywall, inert waste, lumber/plywood over 4 ft)",
    "Charges apply (call 804-365-3220 for current rates); credit card, debit card or check — no cash. Hanover County residents: no charge for brush up to 4 in. diameter and 6 ft long (low-sided pickup volume) or, with a Public Works permit for oversized vehicles, household waste up to 4,000 lb a year",
    "Hanover County's transfer station for commercial and charged waste; businesses must use this site rather than the residential convenience centers. 804-365-3220",D19))
add("New Orleans",
  F("Jefferson Parish Lafitte Drop-Off Site","Treasure Street, Jean Lafitte, LA 70067","Tue–Sun 9am–5:30pm (closed observed holidays)",JP,
    "Garbage and trash; white goods; bulky waste; scrap metal; tree and yard waste; construction debris. No additional materials (no tires, auto fluids, e-waste or batteries at this site). Not accepted: CRT TVs/monitors, light bulbs, copiers, stereos, toner",
    "Free for residents with curbside garbage collection in unincorporated Jefferson Parish and Jean Lafitte; contractors, commercial users and other Jefferson Parish municipalities (Kenner, Gretna, Westwego, Harahan, Grand Isle) pay $14 per pickup truck or $20 per trailer (card only, no cash)",
    "Self-service: unload debris into roll-off containers yourself. Bring a driver's license or water bill to verify residence; residents are limited to 2 visits per day. Dump trailers and rented box trucks are not accepted, and Lafitte may limit trailer size further because the site is small. (504) 731-4612",D19))
OCL="https://ocfl.net/WaterGarbageRecycling/LandfillandTransferStations.aspx"
add("Orlando",
  F("Orange County Landfill (HHW, electronics & tires)","5901 Young Pine Road, Orlando, FL 32829","Mon–Sat 8am–5pm (household hazardous waste Mon–Sat 8am–5pm; bulk tire loads Mon–Fri 8am–4pm); closed Thanksgiving and Christmas",OCL,
    "Household hazardous waste free for Orange County residents (paint products, pesticides, propane tanks up to 100 lb, cooking oil, fluorescent bulbs, car fluids, rechargeable batteries, household cleaners, pool chemicals) and electronics with a circuit board (phones, computers, tablets, TVs except rear-projection, VCRs, CD players, stereos); waste passenger tires (up to 8 per load); garbage, C&D debris, yard waste; freon appliances. Not accepted at HHW drop-off: tires, rear-projection TVs, ammunition, explosives, fireworks, flares, prescription drugs",
    "HHW and electronics free for Orange County residents. Disposal: $10 minimum charge; passenger tires $3 each (max 8); more tires or LT/other tires $249/ton; garbage $56.40/ton; C&D $42.70/ton; yard waste $48.70/ton; freon appliances $10 minimum (rates effective Oct 1, 2026). Check, cash and major credit cards",
    "Orange County Utilities Solid Waste. No commercial waste at the HHW drop-off; paint and chemicals limited to 25 gallons per vehicle. Vehicles/trailers under 30 ft use the small-vehicle drop-off (manual unloading only). HHW details: https://www.orangecountyfl.net/tabid/986/default.aspx. (407) 836-6601",D19),
  F("McLeod Road Transfer Station","5000 L.B. McLeod Road, Orlando, FL 32811","Mon–Sat 8am–5pm for non-account customers; yard waste Sat only 8am–5pm; closed Thanksgiving and Christmas",OCL,
    "Garbage (Class I solid waste); yard waste on Saturdays only. Tires not accepted at this time; C&D debris only at the Landfill",
    "$56.40/ton garbage; yard waste charged at the Class I rate ($56.40/ton); $10 minimum charge (rates effective Oct 1, 2026)",
    "Orange County Utilities transfer station. For household hazardous waste use the Orange County Landfill or Porter Transfer Station. (407) 836-6601",D19))
# Re-verified against the official page on 2026-11-19 (no listing text changed).
REVERIFIED19={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Parma Service Garage (HHW drop-off day)","Securis First Saturday Electronics Recycling (CVWMA)",
  "Porter Transfer Station HHW","Hanover Mechanicsville Convenience Center","Hanover Courthouse Convenience Center","Hanover Elmont Convenience Center",
  "Hanover Beaverdam Convenience Center","Hanover Doswell Convenience Center","Hanover Montpelier Convenience Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED19: f["checked"]=D19
# --- Nov 20 2026 daily pass additions (each verified against cited official source on 2026-11-20) ---
D20="2026-11-20"
SEML="https://www.seminolecountyfl.gov/departments-services/environmental-services/solid-waste-management/locations"
SEMH="https://www.seminolecountyfl.gov/departments-services/environmental-services/solid-waste-management/hazardous-and-special-waste"
SEMR="https://www.seminolecountyfl.gov/departments-services/environmental-services/solid-waste-management/rates"
add("Orlando",
  F("Seminole County Central Transfer Station (HHW, electronics & tires)","1950 State Road 419, Longwood, FL 32750","Mon–Sat 7:30am–5:30pm; Household Hazardous Waste Tunnel Mon–Sat 8am–5pm",SEML,
    "Household hazardous waste (paints, stains, sealants, thinners and strippers; pesticides and herbicides; pool and lawn chemicals; solvents; glues; mercury devices; fluorescent tubes and CFLs; disinfectants and corrosive liquids); used motor oil (up to 20 gal), antifreeze, car batteries, gasoline (up to 5 gal), brake/transmission/power-steering fluid; lead-acid, Ni-Cd, mercury, gel cell and lithium batteries; propane tanks; sharps in a sealed container; electronics (computers, monitors, TVs, printers, cell phones, audio-visual equipment); waste tires (limit 4 per person); cooking oil; household garbage, yard waste and recyclables",
    "HHW and electronics free for all Seminole County residents, including residents of incorporated cities. Passenger tires $3.16 each (limit 4); Class I waste and yard waste $41.63/ton covered, $83.25/ton uncovered (rates effective Sept 25, 2024)",
    "Seminole County Solid Waste Management Division. Businesses are not permitted to drop off hazardous materials through the HHW program. The HHW Tunnel and ReUse Shop (free usable household products, Mon–Sat 8am–4pm) are inside the transfer station. HHW item list: "+SEMH+". 407-665-2262",D20),
  F("Seminole County Landfill (tires & automotive fluids)","1930 E. Osceola Road, Geneva, FL 32732","Daily 7:30am–5:30pm",SEML,
    "Waste tires (limit 10 per person; oversized tires charged by weight); used oil, oil filters, lead-acid batteries and propane tanks (the landfill takes automotive fluids and tires only, not other household hazardous waste); Class I and Class II waste; yard waste; construction and demolition debris; white goods and appliances; boats (after inspection, by appointment); asbestos (by appointment)",
    "Passenger tires $3.16 each (limit 10); oversized tires $211/ton covered; Class I, Class III and yard waste $41.63/ton covered, $83.25/ton uncovered (rates effective Sept 25, 2024). Cash and credit cards (card connectivity may occasionally be limited)",
    "Seminole County Solid Waste Management Division; serves residents and commercial customers. For paint, chemicals and electronics, use the HHW Tunnel at the Central Transfer Station in Longwood. Rates: "+SEMR,D20))
MDT="https://www.miamidade.gov/global/service.page?Mduid_service=ser1464797123341331"
mdthours="Daily 7am–5:30pm; closed Martin Luther King Jr. Day, Independence Day and Christmas Day"
mdtacc="Up to 4 standard automobile tires (no more than 48 in. diameter); used motor oil; used electronics (computer monitors and TVs, personal computers, keyboards, hard drives, printers, VCRs, audio/video equipment, cell phones, hand-held radios); household trash; tree and yard cuttings; up to 3 cubic yards of construction and demolition debris per day; white goods (stoves, refrigerators, water heaters, washers, dryers, freezers); mattresses; wooden and chain-link fence (up to 3 cubic yards). No garbage (food or kitchen waste)"
mdtfee="No charge for Miami-Dade Department of Solid Waste Management residential waste fee customers"
mdtnote="Only residential waste fee customers in unincorporated Miami-Dade County and Aventura, Cutler Bay, Doral, Miami Gardens, Miami Lakes, Opa-locka, Palmetto Bay, Pinecrest, Sunny Isles Beach and Sweetwater may use the centers. Present a valid Florida driver's license or ID card (scanned to match an eligible property address; otherwise submit the TRC Access Form). No oversize vehicles: vans over 11,000 lb GVW, pickups over 15,000 lb GVW, or trailers larger than 10 ft x 6 ft x 6 ft. Questions: call 311"
add("Miami",*[F(f"{n} Trash and Recycling Center",a,mdthours,MDT,mdtacc+(" Cardboard recycling also accepted." if cb else ""),mdtfee,mdtnote,D20) for n,a,cb in [
  ("Golden Glades","140 NW 160th Street, Miami, FL 33169",True),
  ("North Dade","21500 NW 47 Avenue, Miami, FL 33055",False),
  ("Palm Springs North","7870 NW 178th St, Hialeah, FL 33015",False),
  ("Sunset Kendall","8000 SW 107th Ave, Miami, FL 33173",True),
  ("Moody Drive","12970 SW 268th St, Homestead, FL 33032",True)]])
# Re-verified against the official page on 2026-11-20 (no listing text changed).
REVERIFIED20={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Parma Service Garage (HHW drop-off day)","Securis First Saturday Electronics Recycling (CVWMA)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED20: f["checked"]=D20
# --- Nov 21 2026 daily pass additions (each verified against cited official source on 2026-11-21) ---
D21="2026-11-21"
GOOC="https://www.goochlandva.us/289/Convenience-Centers"
GOOCV="https://cvwma.com/recycling/goochland/"
goochours="Daily 7:30am–6pm (closed county holidays and other announced closures)"
goocacc=("Automobile tires (fee; up to 19 in. on or off rim, 19–24 in. off rim, agricultural tires 24.5–42 in. off rim); used motor oil, automatic transmission and power-steering fluid, gear and hydraulic oil, diesel and fuel oil (oil drum); oil filters; antifreeze; "
  "leaded/unleaded gasoline, motor-oil additives, oil-based paint, stains, varnish/shellac, polyurethane, primer, lacquer and paint thinners, mineral spirits and turpentine (paint drums); rechargeable and lead-acid batteries; propane tanks; "
  "electronics at the permanent electronics trailer (computers, laptops, monitors, printers, keyboards, TVs, stereos, VCRs, cell phones; small consumer appliances, power tools, fans and lamps not accepted in the electronics program); "
  "appliances/white goods (Freon recovery); household trash; drop-off recycling (mixed paper, cans, plastic containers #1–7, cartons, glass)")
goocfee="Free for county residents for household trash and recyclables. Tires: up to 19 in. off rim $2, up to 19 in. on rim $6, 19–24 in. off rim $13, agricultural tires 24.5–42 in. off rim $30 (large loads may be referred to a landfill). Fees also apply to air conditioners, brush and refrigerators/Freon appliances"
goocnote=("Operated by Goochland County; county residents only with proof of residency (County Code Sec. 7-71: only county residents may use county-owned waste facilities). "
  "Motor oil, paint/solvent and electronics locations per the Central Virginia Waste Management Authority Goochland recycling guide: "+GOOCV+". "
  "County Code Sec. 7-71 also lists hazardous waste, solvents and oil among items not to be disposed of at county facilities, so use only the designated oil and paint drums and ask the attendant before unloading. Latex paint: county says dry it out completely and put it in the trash. ")
add("Richmond",
  F("Goochland Central Convenience Center","1908 Hidden Rock Lane, Maidens, VA 23102",goochours,GOOC,goocacc,goocfee,goocnote+"804-556-5374",D21),
  F("Goochland Western Convenience Center","3455 Hadensville-Fife Road, Goochland, VA 23063",goochours,GOOC,goocacc+"; Goodwill clothing and shoe box",goocfee,goocnote+"804-556-5375",D21),
  F("Powhatan County Convenience Center","2407 Mitchell Road, Powhatan, VA 23139","Tue–Sun 8am–6pm; closed New Year's Day, Memorial Day, Fourth of July, Labor Day, Columbus Day, Veterans Day, Thanksgiving (page lists Nov 25–26) and Christmas (Dec 24–25)","https://www.powhatanva.gov/305/Convenience-Center",
    "Used tires (fee); used motor oil, automatic transmission and power-steering fluid, gear and hydraulic oil, diesel and fuel oil; motor-oil additives; oil filters; antifreeze; gasoline; oil-based paint, varnish/shellac, stains and tints, lacquer thinners, polyurethane, primers, mineral spirits, turpentine and other flammable solvents; lead-acid and rechargeable batteries (no fee); propane tanks; appliances/white goods; household trash; drop-off recycling (cans, bottles, paper, cardboard, cartons); Goodwill donation trailer. Latex paint not accepted for recycling (dry it out and put it in the trash)",
    "Tires: passenger car/small truck $2, on rims $7, large truck (over 19 in.) $13, large truck on rim $19, tractor $26. Appliances with CFCs $25, without $15. Pickup-load disposal $30 small / $40 regular / $70 larger (up to 10 cu yd); one free pickup load of residential C&D waste per month. No fee for car and rechargeable batteries",
    "Operated by Powhatan County Public Works. A Powhatan Convenience Center sticker is required as proof of residency (bring vehicle registration showing a Powhatan County address to get one). Commercial waste is not accepted. Fees: https://www.powhatanva.gov/307/Fee-Schedule. Item locations per the CVWMA Powhatan recycling guide: https://cvwma.com/recycling/powhatan/. Electronics: CVWMA says to use reputable recyclers or special events such as the first-Saturday Securis event in Henrico; the county's Recycling page lists electronics among acceptable items, so call before bringing them. 804-598-5673",D21))
HOURC="https://www.houstontx.gov/solidwaste/recycling-centers"
HOUE="https://www.houstontx.gov/solidwaste/ewaste"
houid="Proof of address: a current Texas-issued ID (driver's license, DPS ID, License to Carry or Consulate ID) or a current City of Houston utility bill or lease; for recycling only a current Texas-issued ID is sufficient. Residents may use the recycling centers up to 4 times per month (once per week); arrive at least 15–30 minutes before closing. "
add("Houston",
  F("Westpark Consumer Recycling Center","5900 Westpark, Houston, TX 77057","Tue–Sat 8am–5pm",HOURC,
    "Residential electronics (computers, laptops, monitors, printers, TVs including CRT TVs up to 36 in., cell phones, routers, cables, UPS units, copiers, fax machines, toner and ink cartridges); tires (up to 5, without rims); B.O.P.A. — batteries, oil, latex paint and antifreeze; scrap metal; recyclables (paper, cardboard, cartons, cans, glass, plastics #1–5 and #7). Not accepted: household hazardous waste chemicals, oil-based paint, heavy trash, garbage, alkaline household batteries in the electronics program",
    "Residential electronics accepted at no additional charge (other fees not stated)",
    "City of Houston Solid Waste Management Department. "+houid+"The Recycling Centers page lists B.O.P.A. (batteries, oil, latex paint and antifreeze) as accepted but also lists “Hazardous materials: Chemicals, oil, fuel” as not accepted, so call 311 before bringing motor oil. Electronics details: "+HOUE+".",D21),
  F("Ellington/Clear Lake Neighborhood Recycling Center","246 Loop Rd., Houston, TX 77034","Open 7 days a week 8am–8pm; electronics recycling event 2nd Saturday of each month 9am–3pm",HOURC,
    "Recyclables (paper, cardboard, cartons, cans, glass, plastics #1–5 and #7); residential electronics at the monthly 2nd-Saturday event (computers, laptops, monitors, printers, TVs including CRT TVs up to 36 in., cell phones, routers, cables, UPS units, copiers, fax machines, toner and ink cartridges). Not accepted at the electronics event: vacuum cleaners, CRT TVs over 36 in., radios, game consoles, microwaves and other appliances, fluorescent bulbs, smoke detectors, alkaline batteries, paint cans",
    "",
    "City of Houston Solid Waste Management Department. "+houid+"Electronics are taken only at the monthly 2nd-Saturday event (details: "+HOUE+"). The Recycling Centers page also lists tires and B.O.P.A. in a general accepted-materials list without naming sites, so call 311 before bringing tires, oil or batteries.",D21))
# Re-verified against the official page on 2026-11-21. Boston and Parma notes updated: today's Nov 21 event is the last date each source lists.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Zero Waste Day Drop-Off – Millennium Park":
            f["notes"]="Boston residents only; photo ID, utility bill or lease. Rescheduled from Sept 26. Do not arrive before 8:30am; no entry after noon. This Nov 21 event is the only Zero Waste Day the City currently lists; no later date is posted yet."
        if f["name"]=="Parma Service Garage (HHW drop-off day)":
            f["notes"]=f["notes"].replace("March 28, October 3 and November 21 (the first two have been held)","March 28, October 3 and November 21 (the first two have been held; November 21 is the last 2026 date and no 2027 dates are posted yet)")
REVERIFIED21={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Parma Service Garage (HHW drop-off day)","Securis First Saturday Electronics Recycling (CVWMA)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED21: f["checked"]=D21
# --- Nov 22 2026 daily pass additions (each verified against cited official source on 2026-11-22) ---
D22="2026-11-22"
NKS="https://www.newkent-va.us/300/Refuse-Recycling"
add("Richmond",
  F("New Kent County Main Refuse Site (Route 618)","6301 Olivet Church Road, New Kent, VA 23124","Daily 7am–7pm (closed Thanksgiving, Christmas and New Year's Day)",NKS,
    "Televisions and computer monitors (one per day); lead-acid batteries; used paint; used motor oil, oil filters and antifreeze; empty propane tanks; scrap metal; appliances (washers, dryers, refrigerators, stoves); household brush up to 6 in. diameter; bagged leaves; household trash; drop-off recycling (cardboard, mixed paper, newspapers, aluminum, glass, plastics #1–7). Not accepted: tires, toxic chemicals, gasoline, automobile chassis, concrete and bricks, brush over 6 in.",
    "No charge for county residents dropping off trash and recycling. CVWMA's New Kent guide lists a $15 fee to remove Freon from appliances",
    "Operated by New Kent County General Services; county residents only. Proof of residency each visit: a New Kent refuse & recycling decal, a valid driver's license, or a signed Temporary Refuse & Recycling Authorization Form. Not designed for commercial waste or construction materials. Rechargeable batteries and small electronics per the CVWMA New Kent recycling guide: https://cvwma.com/recycling/new-kent/. The county's other three sites (Route 612 Quinton, Route 634 Barhamsville, Route 647 Lanexa) also take used motor oil, oil filters and antifreeze. (804) 966-2686",D22),
  F("Prince George County Convenience Center","3100 Union Branch Road, South Prince George, VA 23805","Daily 7am–6pm during Daylight Saving Time (early March–early November); daily 8am–5pm during Eastern Standard Time. Closed New Year's Day, Easter Sunday, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas Day; closes at noon New Year's Eve and Christmas Eve",
    "https://www.princegeorgecountyva.gov/departments/general_services/convenience_center_-_refuse_recycling/index.php",
    "Car and light-duty truck tires (fee; no rims, no farm implement, tractor or commercial tires); electronics (TVs, monitors and terminals carry a fee); used motor oil only (no cooking oil); used antifreeze; fluorescent bulbs; NiCad and automotive batteries; appliances/items containing Freon (fee); mattresses and box springs (fee); household trash (by weight); recycling (glass, plastics, paper, cardboard, cans); yard waste and metals (by weight). Not accepted: propane tanks; oil-based paint and other household hazardous waste (county says to use a professional hazardous waste disposal company); latex paint goes in the trash once dried",
    "Recycling: no charge. Trash and debris 6 cents per pound (minimum $3). Tires $10 each (varies by size). Televisions, monitors, terminals $30 each. Items containing Freon $20 each. Mattress or box spring $30 each",
    "Operated by Meridian Waste for Prince George County. Residents present identification establishing county residency. Battery types per the county Recycling Centers page: https://www.princegeorgecountyva.gov/departments/general_services/convenience_center_-_refuse_recycling/recycling_centers.php. Department of General Services (804) 722-0775; center (804) 733-2795",D22))
HCC="https://hcfl.gov/residents/property-owners-and-renters/trash-and-recycling/community-collection-centers-ccc"
hccacc="Electronics (computers, monitors, keyboards, routers, phones, TVs, printers, fax machines, radios, stereo components, VCR/DVD players); paint (latex and oil-based), stain and varnish; rechargeable batteries (individually bagged) and lead-acid batteries (auto, marine, motorcycle); tires; appliances and bulky items; scrap metal; recycling drop-off. Not accepted: alkaline batteries, commercial waste, large batteries over 12 x 12 in."
hccfee="Residential customers' annual solid waste assessment includes 10 cubic yards of bulky waste/appliance disposal per year and up to 12 tires per year; tires over 12 per year must go to the Southeast County Landfill at the tipping fee"
hccnote=("Hillsborough County Community Collection Center (CCC). Bring a photo ID with your Hillsborough County residential address (photo ID only for batteries, paint and electronics; no ID for recyclables). Tires, bulky waste and appliances are only for County Solid Waste customers and also need a printed or digital copy of your current property tax bill; residents of Tampa, Temple Terrace and Plant City who pay a city for waste service should use their city's options for tires and bulky items. "
  "Limits: 5 intact electronic items per household per month (monitors, keyboards, routers and mice not counted); 10 one-gallon and 5 five-gallon paint containers per household per month; 12 tires per year. Businesses are not authorized to use CCCs. Hand unloading only. Paint/electronics limits: https://hcfl.gov/residents/property-owners-and-renters/trash-and-recycling/discarding-paint-and-electronics. (813) 272-5680")
add("Tampa",
  F("Northwest County Solid Waste Facility (Community Collection Center)","8001 W. Linebaugh Ave., Tampa, FL 33625","Mon–Sat 7:30am–5pm","https://hcfl.gov/locations/northwest-county-solid-waste-facility",hccacc+"; yard and wood waste; cooking oil (CORE cabinet); donation drop-off",hccfee,hccnote,D22),
  F("Alderman's Ford Solid Waste Facility (Community Collection Center)","9402 County Road 39, Plant City, FL 33567","Mon–Sat 7:30am–5pm (hand-unloading only)","https://hcfl.gov/locations/aldermans-ford-solid-waste-facility",hccacc,hccfee,hccnote,D22),
  F("Wimauma Solid Waste Facility (Community Collection Center)","16180 West Lake Drive, Wimauma, FL 33598","Mon–Sat 7:30am–5pm","https://hcfl.gov/locations/wimauma-solid-waste-facility",hccacc,hccfee,hccnote,D22))
# Re-verified against the official page on 2026-11-22. Boston's events list now shows no upcoming Zero Waste Day; Parma's Nov 21 day (last 2026 date) has been held.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Zero Waste Day Drop-Off – Millennium Park":
            f["notes"]="Boston residents only; photo ID, utility bill or lease. Rescheduled from Sept 26. The Nov 21, 2026 event has been held, and as of Nov 22 the City's Zero Waste Days page says there are no related events available; no next date is posted yet."
        if f["name"]=="Parma Service Garage (HHW drop-off day)":
            f["notes"]=f["notes"].replace("March 28, October 3 and November 21 (the first two have been held; November 21 is the last 2026 date and no 2027 dates are posted yet)","March 28, October 3 and November 21 (all three have been held; no 2027 dates are posted yet)")
REVERIFIED22={"Zero Waste Day Drop-Off – Millennium Park","Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Parma Service Garage (HHW drop-off day)","Securis First Saturday Electronics Recycling (CVWMA)",
  "Sheldon Road HHW Collection Center","South County HHW Collection","Hillsborough Heights HHW Collection Site"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED22: f["checked"]=D22
# --- Nov 23 2026 daily pass additions (each verified against cited official source on 2026-11-23) ---
D23="2026-11-23"
add("Cleveland",
  F("Brook Park Service Garage (HHW drop-off)","19065 Holland Road, Brook Park, OH","Year-round. April–November: Mon–Fri 8am–7pm and Sat 9am–1pm. November–April: Saturdays only, 9am–1pm",CUYU.format("brookpark"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the Brook Park Service Garage; "+CUYCALL+CUY,D23))
NKA="Used motor oil, oil filters and antifreeze; household trash; bagged leaves; drop-off recycling (corrugated cardboard, mixed paper and boxes, newspapers, aluminum, glass, plastics #1–7; no plastic bags or Styrofoam). Not accepted: tires, toxic chemicals, gasoline, automobile chassis, concrete and bricks, brush over 6 in. TVs/monitors, lead-acid batteries, paint and appliances are listed only for the Main Refuse Site (Route 618)"
NKN="Operated by New Kent County General Services; county residents only. Proof of residency each visit: a New Kent refuse & recycling decal, a valid driver's license, or a signed Temporary Refuse & Recycling Authorization Form. Closed-toe shoes required. Not designed for commercial waste or construction materials. Closed Thanksgiving, Christmas and New Year's Day. General Services (804) 966-8514. "
add("Richmond",
  F("New Kent County Refuse Site (Route 612, Quinton)","7050 Airport Drive, Quinton, VA 23141","Daily 7am–8pm (closed Thanksgiving, Christmas and New Year's Day)",NKS,NKA,"No charge for county residents",NKN+"Site phone (804) 932-8745",D23),
  F("New Kent County Refuse Site (Route 634, Barhamsville)","17120 Polishtown Road, Barhamsville, VA 23011","Mon–Wed and Fri–Sat 7am–7pm; Sun 10am–7pm; closed Thu (and Thanksgiving, Christmas, New Year's Day)",NKS,NKA,"No charge for county residents",NKN+"Site phone (804) 843-3496",D23),
  F("New Kent County Refuse Site (Route 647, Lanexa)","12400 Old Telegraph Road, Lanexa, VA 23089","Tue–Sat 7am–7pm; Sun 10am–7pm; closed Mon (and Thanksgiving, Christmas, New Year's Day)",NKS,NKA,"No charge for county residents",NKN+"Site phone (804) 966-5203",D23))
add("Columbus",
  F("SWACO Recycling Convenience Center","2566 Jackson Pike, Columbus, OH 43223","Mon–Fri 9:30am–5pm; Sat 9am–4pm (see SWACO's 2026 holiday schedule for limited hours and closures)","https://www.swaco.org/disposal/facilities/recycling-convenience-center/",
    "Tires (fee); car batteries; motor oil, oil filters and antifreeze; electronics: CRT and flat computer monitors, CRT and LCD TVs (fees), household electronics including cell phones, printers and VCRs, string lights; household batteries including alkaline and lithium-ion, and power batteries; paint: latex, oil-based and spray paint; fluorescent bulbs and CFLs; appliances (including Freon appliances); fats, oils and grease; food scraps; select yard waste; scrap metal; bicycles; Styrofoam; paper shredding; mattresses and box springs (until Nov 30, 2026); basic recycling (cardboard, paper, cartons, glass, cans, plastic bottles). Not accepted: soil or dirt, treated wood",
    "Fees for some items: tires $5.00 each; LCD TV $15.00; CRTs under 20 in. $25.00, under 35 in. $35.00, over 35 in. $45.00 (fees subject to change). Credit, debit or check only; 3% card processing fee",
    "Operated by the Solid Waste Authority of Central Ohio (SWACO) for Franklin County residents only. Household chemicals not taken here go to SWACO's free HHW Facility at 645 E. 8th Avenue. SWACO (614) 871-5100",D23))
add("Kansas City",
  F("KCMO Waste Tire Drop-Off (Environmental Campus)","4707 Deramus Ave., Kansas City, MO 64120","First Saturday of each month, March through November (except holidays), 8am–noon. No December–February drop-off days",
    "https://www.kcmo.gov/city-hall/trash/ncap",
    "Waste tires, rimmed or rimless: car, truck, tractor, lawnmower and bike tires; rims without tires",
    "Cash only. Car tire $1.50 rimless / $3.00 on rim; truck tire $4.00 / $8.00; tractor tire $11.00 / $17.00; rim without tire $0.50; lawnmower or bike tire $0.50; $2.00 extra per muddy tire. Neighborhood groups with an approved letter drop off at no charge",
    "City of Kansas City, MO residents only; proof of residence required. Not intended for businesses. Tires are not collected with residential trash. Questions: Arthur.Baker@kcmo.org. KCMO 311: 816-513-1313",D23))
# Re-verified against the official page on 2026-11-23 (event dates unchanged; source-backed answers reviewed).
REVERIFIED23={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "SWACO Household Hazardous Waste Drop-Off","Household Hazardous Waste Facility","Jefferson Parish Metairie Drop-Off Site","Jefferson Parish Marrero Drop-Off Site"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED23 and not (f["name"]=="Household Hazardous Waste Facility" and m["city"]!="Kansas City"): f["checked"]=D23
# --- Nov 24 2026 daily pass additions (each verified against cited official source on 2026-11-24) ---
D24="2026-11-24"
add("Cleveland",
  F("Bay Village Service Garage (HHW drop-off)","31300 Naigle Road, Bay Village, OH","Seasonal: last Friday of each month, March–October, 7:30am–3pm; 2026 Saturday drop-offs Apr 25 and Sep 26, 8am–noon. No drop-off dates in January, February, November or December",CUYU.format("bay-village"),
    CUYACC+". Bay Village also does not take ammunition, medical waste or smoke detectors","Free (Cuyahoga County HHW program)","Drop-off is at the Bay Village Service Garage; "+CUYCALL+CUY+" Bay Village Service Department (440) 871-1221",D24))
BALG2="https://www.baltimorecity.gov/publicworks/trash-recycling/drop-off-center-guide"
add("Baltimore",
  F("Quarantine Road Landfill & Residential Recycling Center","6100 Quarantine Road, Baltimore, MD","Mon–Sat 9am–3:30pm (small/large haulers and landfill use: Mon–Sat 9am–3:30pm)",BAL,balacc,
    "Free for Baltimore City residents dropping off recycling, electronics, appliances and household waste. Effective Nov 1, 2025, $135 per ton for commercial haulers and for residents disposing of non-hazardous solid waste at the landfill; residential C&D accepted only here, at the scale house, for $135 per ton",
    balnote+". Small haulers with a valid permit may use this site, and all large haulers must use it. Does not accept hazardous C&D materials, lead-based or asbestos-containing materials, or free-flowing liquids such as wet paint. 410-396-3772",D24))
BCO="https://www.baltimorecountymd.gov/departments/public-works/solid-waste/drop-off-centers"
BCM="https://www.baltimorecountymd.gov/departments/public-works/solid-waste/hhw/accepted-materials"
bcfee="In most cases free for Baltimore County residents, up to 10 visits per year; after 10 visits, materials must go to the Eastern Sanitary Landfill at a prorated $125 per ton. Commercial haulers need a Baltimore County commercial account (MSW $125/ton, special handling $200/ton, organics and brush $65/ton); non-account holders pay a $10 minimum per transaction"
bcnote=("Operated by the Baltimore County Bureau of Solid Waste Management (Baltimore County, Maryland — separate from Baltimore City) for county residents; commercial haulers need a county commercial account. "
  "Item-by-facility rules: "+BCM+". Customer service for all three county drop-off centers: 410-887-2000")
bcbase="Tires: up to four clean passenger tires, off rims (no racing slicks); electronics (PCs, VCRs, phones, TVs, monitors; residential only); used motor oil, diesel, heating and hydraulic oil (max 25 gallons, no 55-gallon drums); antifreeze; lead-acid (auto, boat) and rechargeable household/tool batteries; propane tanks up to 20 lb; mercury thermometers and thermostats; fluorescent bulbs (10 per visit); scrap metal; single-stream recycling; household trash; yard materials"
add("Baltimore",
  F("Baltimore County Eastern Sanitary Landfill Drop-Off Center (White Marsh)","6259 Days Cove Road, White Marsh, MD 21162","Mon–Sat 7:30am–3:30pm (no admittance after 3:15pm)",BCO,
    bcbase+"; gasoline (max 25 gallons). Not accepted here: paint, household chemicals/solvents and pesticides (take those to the Central Acceptance Facility in Cockeysville)",bcfee,bcnote,D24),
  F("Baltimore County Central Acceptance Facility (Cockeysville)","201 West Warren Road, Cockeysville, MD 21030","Mon–Sat 7am–4pm (entrance on Drop Off Drive, off Warren Road)",BCO,
    bcbase+"; gasoline (max 25 gallons); household hazardous waste: latex and oil paint (max 20 gallons per visit, residential only), acids, chemicals and solvents, pesticides and herbicides (residential only), cooking oil, oil filters",bcfee,bcnote,D24),
  F("Baltimore County Western Acceptance Facility (Halethorpe)","3310 Transway Road, Halethorpe, MD 21227","Mon–Sat 7am–4pm",BCO,
    bcbase+". Not accepted here: gasoline, paint, household chemicals/solvents and pesticides (take paint and chemicals to the Central Acceptance Facility in Cockeysville)",bcfee,bcnote,D24))
FXH="https://www.fairfaxcounty.gov/publicworks/recycling-trash/household-hazardous-waste"
fxacc=("Household hazardous waste: aerosols, antifreeze and automotive fluids, gasoline, motor oil, rechargeable batteries, cooking oil, pool chemicals, household cleaners, lawn and garden chemicals and pesticides, oil-based paint, paint thinners, stains and varnish, mercury devices, CFLs and fluorescent tubes, propane tanks up to 20 lb; "
  "e-waste (TVs, computers, gaming systems, keyboards, speakers, cords); separated recycling incl. used motor oil, antifreeze and automobile batteries; bicycles; textiles; household trash. "
  "Not accepted at HHW: ammunition, explosives, illegal fireworks, LED bulbs, radioactive materials, hazardous waste pharmaceuticals, propane tanks over 20 lb, compressed gas cylinders, business hazardous waste")
fxfee="Household hazardous waste is free for Fairfax County residents; common 20 lb barbecue propane tanks are accepted for a fee"
fxnote=("Operated by Fairfax County Department of Public Works and Environmental Services (Fairfax County, Virginia; it serves Fairfax County residents, not DC residents). Free HHW disposal is for Fairfax County residents only; proof of residency may be required (driver's license, state ID, property tax bill or utility bill). "
  "Business hazardous waste is not accepted. Latex paint: let it dry and put it in the trash, or bring cans you can't dry to the HHW area. HHW program: "+FXH+"; HHW questions 703-324-5230. ")
add("Washington",
  F("Fairfax County I-66 Transfer Station (HHW & e-waste)","4618 West Ox Road, Fairfax, VA 22030","Residents: trash, recycling and food scraps Mon–Fri 7am–5pm, Sat–Sun 7am–4pm. HHW and e-waste: Mon 7am–5pm; Tue and Thu 12–5pm; Fri 7am–5pm; Sat–Sun 7am–4pm; closed Wed. Holiday closures: see the county's holiday hours (complex closed Thanksgiving Day)",
    "https://www.fairfaxcounty.gov/publicworks/recycling-trash/i-66-transfer-station",fxacc,fxfee,fxnote+"I-66 Transfer Station 703-631-1179",D24),
  F("Fairfax County I-95 Landfill Complex (HHW & e-waste)","9850 Furnace Road, Lorton, VA 22079","Residents: trash, recycling and food scraps Mon–Fri 7am–5pm, Sat–Sun 7am–4pm. HHW and e-waste: Wed 7am–5pm and Sat 7am–4pm only. Latex-paint-only drop-off (Lot B): Mon–Fri 7am–5pm, Sat–Sun 7am–4pm. Holiday closures: see the county's holiday hours",
    "https://www.fairfaxcounty.gov/publicworks/recycling-trash/i-95-landfill-complex",fxacc+". Latex paint only drop-off at Lot B daily",fxfee,fxnote+"I-95 Landfill Complex 703-690-1703",D24))
next(m for m in M if m["city"]=="Washington")["note"]=("Inside DC there is no permanent HHW or e-cycling drop-off: Fort Totten takes up to 4 tires during regular hours, and HHW and electronics go to registered DPW Special Waste Collection Events. Source: https://dpw.dc.gov/specialwaste. "
  "Fairfax County, Virginia residents can use the county's permanent HHW and e-waste drop-offs at the I-66 Transfer Station and I-95 Landfill Complex (Fairfax County residents only).")
# Under The Sink re-verified 2026-11-24 against its Location & Hours, What's Accepted, What's Not Accepted and Common Questions pages.
for m in M:
    for f in m["facilities"]:
        if m["city"]=="Omaha" and f["name"]=="Under The Sink":
            f["accepts"]=("Household hazardous waste: latex and oil-based paint, spray paint, paint thinner and remover, stains and varnish; pesticides, weed killers and garden chemicals; pool chemicals; cleaning products, drain and oven cleaners; "
              "motor oil, oil filters, antifreeze, gasoline and automotive fluids; automotive batteries, lithium and rechargeable batteries; fluorescent tubes and CFLs; mercury devices; propane bottles up to 1 lb; sharps in a rigid labeled container. "
              "Not accepted: business waste, single-use (alkaline/button) batteries, electronics, tires, appliances, medications, fire extinguishers, smoke detectors, propane tanks over 1 lb")
            f["fees"]="Free, except latex paint and water-based coatings: $1.00 per container, quart size and larger (credit card only)"
            f["notes"]="Under The Sink is the Omaha region's household chemicals disposal facility. Open to Douglas and Sarpy County households only; no waste from farms, businesses, offices, schools or institutions. Saturday drop-off by appointment only (home must be in Douglas or Sarpy County). Holiday schedule: closed Thu–Sat Nov 26–28, 2026 and Dec 25, 2026. 402-444-7465"
            f["checked"]=D24
# Re-verified against the official page on 2026-11-24 (event dates unchanged; no new dates posted).
REVERIFIED24={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Eastern Residential Recycling Center","Gretna Burmaster Waste Drop-Off Site"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED24: f["checked"]=D24
# --- Nov 25 2026 daily pass additions (each verified against cited official source on 2026-11-25) ---
D25="2026-11-25"
CUYPAST=" All 2026 windows have passed; the District has not posted 2027 dates yet"
add("Cleveland",
  F("Euclid Service Garage (HHW drop-off)","25200 Lakeland Boulevard, Euclid, OH","Seasonal (2026): Mar 8–13, Jun 7–12 and Sep 13–18, 8am–3pm."+CUYPAST,CUYU.format("euclid"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the Euclid Service Garage; "+CUYCALL+CUY,D25),
  F("North Olmsted Service Garage (HHW drop-off)","5200 Dover Center Road, North Olmsted, OH","Seasonal (2026): Apr 20–25, Jul 20–25 and Oct 19–24; Mon–Fri 7am–3pm, Sat 9am–noon."+CUYPAST,CUYU.format("north-olmsted"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the North Olmsted Service Garage, on the south side of city hall; "+CUYCALL+CUY,D25),
  F("Westlake Service Center (HHW drop-off)","741 Bassett Road, Westlake, OH","Seasonal (2026): May 11–16 and Sep 14–19; Mon–Fri 8am–6pm, Sat 7:30am–noon."+CUYPAST,CUYU.format("westlake"),
    CUYACC,"Free (Cuyahoga County HHW program)","Drop-off is at the Westlake Service Center; "+CUYCALL+CUY,D25))
SACW="https://wmr.saccounty.gov/us/en/"
add("Sacramento",
  F("Kiefer Landfill (tires, e-waste & ABOP drop-off)","12701 Kiefer Blvd., Sloughhouse, CA 95683",
    "Landfill: Mon–Fri 6:30am–4:30pm; Sat–Sun 8:30am–4:30pm (arrive at least 15 minutes before closing; may close early if the daily vehicle limit is reached). Thanksgiving Day closes at 2pm; Christmas and New Year's Day close at 2pm on weekdays, all day on weekends. ABOP & Special Waste drop-off: Tue–Sat 8:30am–4pm (closed Thanksgiving, Christmas and New Year's Day)",
    SACW+"county-facilities/kiefer-landfill.html",
    "Free residential drop-off: passenger/light-truck tires (rims OK, 4 per day free), e-waste (TVs, CRTs, monitors, computers, laptops, tablets, phones, printers, gaming consoles, stereos), large appliances (2 per day free), small corded appliances and power tools, mattresses and box springs, clean metal, clean inerts. "
    "ABOP & Special Waste facility (residents): antifreeze, household and car batteries, motor oil and filters, cooking oil, latex and oil-based paint, aerosol cans, brake/transmission fluid, fluorescent tubes and bulbs (12 tubes per month), home-generated sharps in sealed containers, mercury thermometers and switches, barbecue propane tanks (limit two). "
    "Not accepted at ABOP: acids, household cleaners, pesticides and herbicides, solvents, paint thinners, gasoline, pool chemicals, ammunition, explosives, medical waste. Products with built-in batteries go to the e-waste area. Also takes household trash, green waste and treated wood (fees)",
    "Free for residents: tires 1–4 per day, e-waste, appliances 1–2 per day, mattresses, clean metal, and ABOP items up to 15 gallons or 125 pounds per month (a load must contain only free items). Tires 5–8 per day $10 each; commercial/semi tires $30 each; trash loads $10 (cars) to $45 (large vans) per vehicle, or $61.35 per ton weighed (2026 fees)",
    "Operated by Sacramento County Department of Waste Management & Recycling. The landfill takes waste from the public, businesses and haulers, and customers do not need to be Sacramento County residents; free e-waste and ABOP drop-off are for residents. Businesses: ABOP and e-waste via the county's Commercial Hazardous Waste program by appointment (916-876-9458), for a fee. "
    "Fees: "+SACW+"county-facilities/kiefer-landfill/fees.html; ABOP: "+SACW+"county-facilities/kiefer-landfill/special-waste.html; free items: "+SACW+"residential-services/free-drop-off-locations/free-drop-off-items.html. (916) 875-5555",D25),
  F("Elk Grove Special Waste Collection Center","9255 Disposal Lane, Elk Grove, CA 95624",
    "Residents: Sat–Wed 9am–4pm. Reuse Room: Sat–Wed 9am–3:30pm (Elk Grove residents only). Small businesses: Wednesdays by appointment only. Closed all City holidays, including Thanksgiving, Christmas Eve, Christmas Day, New Year's Eve and New Year's Day",
    "https://elkgrove.gov/recycling-and-waste/household-hazardous-waste",
    "Household hazardous waste: latex and oil-based paint, paint thinner and stripper, varnish; motor oil, antifreeze, transmission fluid, gasoline and diesel; auto and motorcycle batteries and household batteries; fluorescent and LED bulbs, mercury devices; pesticides, herbicides and fertilizer; pool chemicals; household cleaners; aerosol cans; cooking oil and grease; propane cylinders (5 gal or less); household fire extinguishers; smoke alarms; over-the-counter medicines; sharps in rigid containers; non-friable asbestos (special packaging, max 125 lb). "
    "Electronics: TVs (CRT, LCD, plasma), computers, laptops, monitors, tablets, cell phones, telephones, printers, copiers, fax machines, radios and stereos, VCR/DVD players. "
    "Not accepted: trash, mattresses, Styrofoam (EPS), explosives and ammunition, infectious medical waste, large compressed gas cylinders, radioactive waste, treated wood, prescription (controlled) medications",
    "No fee for Sacramento County residents; proof of residency required (photo ID, utility bill or similar)",
    "Operated by the City of Elk Grove. Open to Elk Grove residents and eligible Sacramento County residents for household hazardous waste and electronics; residents outside Elk Grove may not use the Recycling Area, EPS recycling or the Reuse Room. Qualifying small businesses: Wednesdays by appointment. "
    "Accepted-items list: https://elkgrove.gov/special-waste-collection-center/acceptableunacceptable-hazardous-waste. HHW information line (916) 478-2228 (option 2)",D25),
  F("City of Sacramento HHW Facility (Sacramento Recycling and Transfer Station)","8491 Fruitridge Road, Sacramento, CA 95826","Tue–Sat 8am–5pm",
    "https://www.cityofsacramento.gov/content/dam/portal/pw/RSW/2026-27-service-guide/2026-2027-service-guide-/SacRecycles_2026-2027_ServiceGuide_WEB_v1.0-A_508.pdf",
    "Household hazardous waste: latex and oil-based paint, paint thinners, solvents; used motor oil and filters, antifreeze, brake/transmission fluid, automotive products, gasoline and other flammables; car batteries and household batteries; fluorescent lamps and tubes, mercury thermometers; pesticides and herbicides; pool chemicals; household cleaners; acids and bases; aerosol cans; kitchen oils; propane cylinders; flares; vape pens and e-cigarettes; sharps (special packaging); electronic waste (anything with a plug or that runs on batteries). "
    "Not accepted: air bags, ammunition, asbestos, compressed gas cylinders (except propane and handheld aerosols), explosives and fireworks, infectious and medical waste (except sharps), medications, radioactive and reactive waste, treated wood",
    "Free (maximum 15 gallons or 125 lbs per trip)",
    "City of Sacramento HHW drop-off at the Sacramento Recycling and Transfer Station (City of Sacramento Recycling & Solid Waste Division 2026–2027 Service Guide). Contractor or business waste: call to make an appointment. (916) 737-4880",D25))
CHF="https://cvwma.com/event/chesterfield-county-shred-e-cycle-and-household-hazardous-waste-recycling/"
add("Richmond",
  F("Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)","Chesterfield County Fairgrounds, 10300 Courthouse Road, Chesterfield, VA",
    "Event: Sat Mar 13, 2027, 9am–noon. Next listed date: Sat Oct 30, 2027, 9am–noon",CHF,
    "Household hazardous waste (no fee): acids, drain cleaner, bleach, ammonia, paint thinner, lighter fluid, brake fluid, pool chemicals, oil-based paint (limit 5 gallons), rechargeable batteries (limit 5), fertilizers, pesticides/herbicides, thermostats/thermometers, aerosol cans (limit 10), fluorescent tubes, CFL and LED bulbs (limit 6 each), 3D printing chemicals. "
    "Electronics (fees) and paper shredding (up to 5 small boxes or bags free)",
    "HHW and paper shredding free; CRT TVs $28 (27 inch or less) or $37 (over 27 inch); hard drive, phone and tablet shredding $8–$10.50 per item; other electronics $5.25–$40 per item",
    "Chesterfield County recycling event for county residents, listed on the CVWMA events calendar (Oct 30, 2027 event: https://cvwma.com/event/chesterfield-county-shred-e-cycle-and-household-household-waste-recycling-event/). Limits: acids, bases and solvents under 5 gallons each; pool chemicals 2 bags or 5 containers, under 3 gallons; pesticides/herbicides 5 containers, under 3 gallons; fertilizers 2 bags; thermostats/thermometers 2",D25))
# Re-verified against the official page on 2026-11-25 (event dates unchanged).
REVERIFIED25={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "North Area Recovery Station HHW Drop-Off","Salt Lake County HHW Collection Center","Salt Lake Valley Landfill HHW","Trans-Jordan Landfill HHW"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED25: f["checked"]=D25
# --- Nov 26 2026 daily pass additions (each verified against cited official source on 2026-11-26) ---
D26="2026-11-26"
CUYM="https://cuyahogarecycles.org/recycle-in/{}/"
CUYTIRE="scrap tires (automotive only, 20 in. or less, no rims)"
add("Cleveland",
  F("Garfield Heights Service Garage (scrap tires & HHW drop-off)","13600 McCracken Road, Garfield Heights, OH",
    "Scrap tires: year-round, Mon–Fri 7:30am–3pm. HHW (2026): May 4–8, May 11–15, Sep 8–11 and Sep 14–18, Mon–Fri 7:30am–3pm. All 2026 HHW windows have passed; the District has not posted 2027 dates yet",
    CUYM.format("garfield-heights"),
    "Year-round: "+CUYTIRE+". Seasonal: "+CUYACC,
    "HHW free (Cuyahoga County HHW program); tire drop-off fee not stated by source",
    "City of Garfield Heights Service Garage. Service Department (216) 475-1107. "+CUYCALL+CUY,D26),
  F("Strongsville Service Garage & Transfer Station (computers, tires & HHW)","16099 Foltz Industrial Parkway, Strongsville, OH",
    "Computer equipment (Service Garage loading dock): year-round, Mon–Fri 7am–2:30pm. Scrap tires (Transfer Station): year-round, Mon–Fri 7am–4:30pm, Sat–Sun 8am–2pm. HHW and rechargeable batteries (2026): Apr 28–29 and Aug 25–26, 7:30am–2:30pm. All 2026 HHW windows have passed; the District has not posted 2027 dates yet",
    CUYM.format("strongsville"),
    "Year-round: computer equipment including cell phones (no TVs); scrap tires (no rims); needles and sharps in a SHARPS container or heavy bottle marked SHARPS (Transfer Station). Seasonal: rechargeable batteries; "+CUYACC,
    "HHW free (Cuyahoga County HHW program); fees for computers and tires not stated by source",
    "City of Strongsville Service Garage and Transfer Station share this address. Service Department (440) 580-3124. "+CUYCALL+CUY,D26),
  F("Cleveland Heights Service Center (computer drop-off)","14200 Superior Road, Cleveland Heights, OH",
    "Computer equipment: year-round, Mon–Fri 7am–3:30pm",
    CUYM.format("cleveland-heights"),
    "Computer equipment, including cell phones. Scrap tires and household hazardous waste are not dropped off here: Cleveland Heights collects them curbside (call (216) 691-7300; HHW must be labeled, sealed and boxed; no latex paint; no tires on rims)",
    "",
    "City of Cleveland Heights Service Center. Service Department (216) 691-7300",D26),
  F("University Heights Service Garage (computers, tires & HHW)","2300 Warrensville Center Road, University Heights, OH",
    "Computer equipment: year-round, 8am–3pm. Scrap tires: year-round (hours not stated; call city hall). HHW (2026): Mar 7 and Oct 31, 9am–1pm; the city says events are usually held on the weekends when clocks change. Both 2026 HHW dates have passed",
    CUYM.format("university-heights"),
    "Year-round: computer equipment including cell phones (no TVs); "+CUYTIRE+". Seasonal: "+CUYACC,
    "HHW free (Cuyahoga County HHW program); fees for computers and tires not stated by source",
    "City of University Heights service garage. City hall (216) 932-7800. "+CUY,D26))
add("Richmond",
  F("Colonial Heights Recycling Center","2701 Conduit Road, Colonial Heights, VA 23834",
    "Fri, Sat & Mon 8am–5pm (closed for lunch 12–1pm)",
    "https://www.colonialheightsva.gov/322/Recycling-Center",
    "Category 1 household hazardous waste: latex and oil-based paints, varnish/shellac, stains and tints, lacquer thinners, polyurethane, primers, paint reducers, Varsol, mineral spirits, turpentine, other flammable solvents, leaded and unleaded gasoline and additives, cooking oil, motor oil, oil additives, oil filters, antifreeze. "
    "Also batteries, brush, tree limbs, leaves and grass, appliances, air conditioners, metals, cardboard. "
    "Not accepted: insecticides, poisons, acids and other caustic compounds, PCB-containing appliances; electronic devices (TVs, cell phones, computers, monitors) are prohibited",
    "$10 Freon (CFC) removal fee per appliance, paid in advance at the Billing and Collections Office (201 James Avenue); other fees not stated by source",
    "Operated by the City of Colonial Heights. Valid proof of city residency required. Daily limits: paints 2 gallons, motor oil 4 gallons, antifreeze 4 gallons, other Category 1 HHW 1 gallon; stumps and limbs under 6 inches in diameter. Closed to commercial haulers and contractors; small businesses and apartment complexes need City Manager approval to bring recyclables. (804) 479-7056",D26),
  F("Hopewell Citizen's Convenience Center","507 Station Street, Hopewell, VA 23860",
    "Tue, Wed & Fri 12:30–3:30pm; Sat 8am–4:30pm; closed on observed holidays and in inclement weather",
    "https://www.hopewellva.gov/548/Citizens-Convenience-Center",
    "Tires without rims (up to 8 per year); residential waste; household furniture; mattresses; car seats; major appliances (washers, dryers, stoves, water heaters); refrigerators, freezers, air conditioners and dehumidifiers (CFC removal fee); brush up to 6 in. diameter, yard and garden waste, leaves and pine needles; propane grill tanks (4–40 lb); rechargeable batteries and cell phones; homeowner-performed construction and demolition debris (building permit required). "
    "Not accepted: kitchen or food waste, liquids, paint, petroleum-based products, wet-cell batteries, asbestos and other hazardous products, automobile parts, concrete and masonry, stumps and logs over 6 in.",
    "Tires $1 per passenger tire, $2 per light-truck tire; residential waste $3 (car), $10 (pickup/SUV or single-axle trailer), $35 (dual-axle trailer); brush and yard waste free (dual-axle trailer $10); construction debris $3–$50; $10 CFC removal per appliance; $10 extra for vehicles with raised sides",
    "Operated by the City of Hopewell Department of Public Works, next to the Animal Shelter. City of Hopewell residents only, for waste generated within city limits; businesses and contractors are not allowed. Fees and items from the city's Convenience Center Fees sheet (dated March 2025): https://www.hopewellva.gov/DocumentCenter/View/473/Convenience-Center-Fees-PDF. City of Hopewell 804-541-2200",D26))
HDOH="https://health.hawaii.gov/ewaste/e-waste-collection-locations/"
HDACC=("Covered electronic devices under Hawaii's Electronic Device Recycling and Recovery Law: computers, monitors, laptops, tablets and e-readers, printers, TVs (9 in. screen or larger), fax machines, VCRs, DVD players and recorders, portable digital music players, household routers and modems, "
  "and peripherals (keyboards, mice, cords, power supplies and adapters, computer or TV speakers and sound bars, video game consoles)")
add("Honolulu",
  F("E-Opala (e-waste drop-off, Māpunapuna)","2627 Kilihau Street, Honolulu, HI 96819","Daily 9am–4:30pm",HDOH,HDACC,"",
    "Listed by the Hawaii State Department of Health as an Oahu (City & County of Honolulu) collection location for covered electronic devices. Pick-up collection is available for a fee (contact E-Opala for a quote). (808) 232-2000. Oahu residents can also use the City's e-waste bins at its convenience centers and transfer stations",D26),
  F("T&N Computer Recycling (South Beretania Street)","1436 S Beretania Street, Honolulu, HI 96814","Mon–Fri 9:15am–4:45pm; Sat 8am–3pm; closed for lunch 12:30–1pm",HDOH,HDACC,"",
    "Listed by the Hawaii State Department of Health as an Oahu collection location for covered electronic devices; T&N also has listed locations at 548 Kapahulu Avenue and 693 North King Street, Honolulu, and Ala Loa Street, Kaneohe. (808) 371-0281",D26))
# Re-verified against the official page on 2026-11-26 (event dates unchanged; DC's Eventbrite list still shows Sat Dec 12, 2026 at RFK Lot 8).
REVERIFIED26={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED26: f["checked"]=D26
# --- Nov 26 2026 afternoon data-quality pass (official pages fetched 2026-11-26) ---
# Redirected source URLs already switched to their final https canonicals in the
# constants above. Fees and event notes below are copied only from those pages.
# Recology SF: no general drop-off fee is stated (the "Free; limit of 125 lbs/trip"
# line is under asbestos; the fee table is under the VSQG business program), so fees stay empty.
D26B="2026-11-26"
for m in M:
    for f in m["facilities"]:
        n=f["name"]
        if n=="Dallas County Home Chemical Collection Center":
            f["fees"]=("Free for residents of Addison, Dallas, DeSoto, Duncanville, Farmers Branch, Garland, Highland Park, Irving, Mesquite, Richardson, Rowlett, Sachse, Seagoville, Sunnyvale, University Park, and unincorporated areas of Dallas County (bring a driver’s license and a water or other utility bill as proof). Residents of all other cities must pay a minimum of $100.00 for waste management fees.")
            f["notes"]="Residents of participating cities; 214-553-1765"
        elif n=="North Area Recovery Station HHW Drop-Off":
            f["fees"]="Free for residents, up to 15 gallons or 125 pounds of HHW per month; Very Small Quantity Generator businesses by appointment for a fee"
        elif n=="SWACO Household Hazardous Waste Drop-Off":
            f["fees"]="Most items free for Franklin County residents. Latex and other water-based paints are not part of the free HHW program and can be disposed of for a fee — contact EEI, Inc. at 614-294-1300 (official page says typically $1.00 per gallon)"
        elif n=="Household Hazardous Waste Facility" and m["city"]=="Kansas City":
            f["fees"]="No charge for residents of Kansas City, Mo., and participating communities (proof of residency required, such as a driver’s license or utility bill)"
        elif n=="Household Pollutant Collection Facility":
            f["fees"]="Free for Tulsa residents with a driver's license or City of Tulsa utility bill. Non-Tulsa residents $1.37 per pound (Mastercard or Visa). Residents of Bixby, Broken Arrow, Claremore, Collinsville, Glenpool, Jenks, Owasso, Sand Springs, and unincorporated Tulsa County can use a Metropolitan Environmental Trust voucher; a Sapulpa voucher covers 45 pounds, then $1.37/lb"
        elif n=="Household Hazardous Waste Facility" and m["city"]=="Jacksonville":
            f["fees"]="Duval County residents: free. Conditionally Exempt Small Quantity Generators and non-residents: flammable liquids $4.25 per gallon; latex $1.25 plus a documentation fee. Checks or money orders only, payable to Tax Collector"
        elif n=="Recology SF Household Hazardous Waste Facility":
            if "New Year" not in f["hours"]:
                f["hours"]=f["hours"].rstrip(".")+"; closed New Year’s Day, Fourth of July, Thanksgiving, the Friday after Thanksgiving, December 25 and December 26"
        elif n=="Zero Waste Day Drop-Off – Millennium Park":
            f["notes"]="Boston residents only; photo ID, utility bill or lease. Rescheduled from Sept 26. The Nov 21, 2026 event has been held, and as of Nov 26, 2026 the City's Zero Waste Days page says there are no related events available; no next date is posted."
        elif n=="Parma Service Garage (HHW drop-off day)":
            note=f.get("notes") or ""
            if "as of Nov 26" not in note:
                if "all three have been held" in note:
                    f["notes"]=note.replace("no 2027 dates are posted yet)","no 2027 dates are posted as of Nov 26, 2026)")
                else:
                    f["notes"]=(note.rstrip(".")+". The official 2026 drop-off dates (March 28, October 3 and November 21) have all been held; as of Nov 26, 2026 the official Parma page lists no later date.").lstrip(". ")
REVERIFIED26B={
    "Dallas County Home Chemical Collection Center",
    "Recology SF Household Hazardous Waste Facility",
    "Zero Waste Day Drop-Off – Millennium Park",
    "Parma Service Garage (HHW drop-off day)",
    "North Area Recovery Station HHW Drop-Off",
    "Kiefer Landfill (tires, e-waste & ABOP drop-off)",
    "SWACO Household Hazardous Waste Drop-Off",
    "Household Pollutant Collection Facility",
    "Environmental Service Center – South",
    "Environmental Service Center – North",
    "Residential Drop-Off Center – North",
    "Residential Drop-Off Center – Northwest",
    "Residential Drop-Off Center – Northeast",
    "Residential Drop-Off Center – Southeast",
    "Residential Drop-Off Center – South",
    "Residential Drop-Off Center – Southwest",
    "Westpark Consumer Recycling Center",
    "Ellington/Clear Lake Neighborhood Recycling Center",
    "Fort Totten Transfer Station (tires)",
    "DPW Special Waste Collection Event – RFK Stadium Lot 8",
    "North Wake Multi-Material Recycling Facility",
    "South Wake Multi-Material Recycling Facility",
    "East Wake Multi-Material Recycling Facility",
    "South Wake HHW Facility",
}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED26B:
            # Jacksonville and Kansas City share the name "Household Hazardous Waste Facility"
            if f["name"]=="Household Hazardous Waste Facility" and m["city"] not in ("Jacksonville","Kansas City"):
                continue
            f["checked"]=D26B
# Kansas City and Jacksonville HHW share a name; set checked explicitly.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Household Hazardous Waste Facility" and m["city"] in ("Jacksonville","Kansas City"):
            f["checked"]=D26B
# Preserve previously seeded official fee/hours/notes that the early F() rows
# do not carry. These three were not re-verified on 2026-11-26; do not bump checked.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Recycle & Reuse Drop-off Center" and m["city"]=="Austin":
            f["fees"]="Use of the facility is free for Austin and Travis County residents, except for tires. Fees apply if you do not live in Austin or Travis County."
        elif f["name"]=="ERG Environmental Services (Wayne County HHW)":
            f["fees"]="for a fee"
            f["hours"]="by appointment"
            f["notes"]="Our processing contractor, Environmental Recycling Group in Livonia, accepts residential drop off of HHW by appointment for a fee. You can call them at 734-437-9650. The county also lists a limited free-voucher program."
        elif f["name"]=="Environmental Compliance Center" and m["city"]=="Fresno":
            f["fees"]="Residential (Free, No Appointment Needed). Businesses (Fees May Apply, Appointment Required)."

# --- Nov 26 2026 content-fix pass (Howard-approved): de-duplicate the existing Cuyahoga
# community garage listings with official community-page accepted materials, and enrich thin
# facility pages using only official government or operator source text. Do not invent hours,
# fees, or addresses. Do not add more near-duplicate Cuyahoga garage pages.
CUY_CONTENT_FIX = json.loads('{"accepts": {"Maple Heights Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Warrensville Heights Service Garage (HHW drop-off)": "seasonal scrap tires (April–September; automotive only, 20 in. or less, no rims); household hazardous waste, including latex paint, oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals and household cleaners.", "Lakewood Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (20 in. or less, no rims); household lithium batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "South Euclid Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs; April 1–30 and August 3–28); scrap tires (August 24–September 18, 2026; automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Beachwood Public Service Center (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Bedford Heights Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Brooklyn Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Lyndhurst Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Solon Service Department (HHW drop-off)": "computer equipment including cell phones (no TVs); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Rocky River Transfer Station (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners).", "Broadview Heights Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Olmsted Falls Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "North Royalton Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Moreland Hills Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Parma Service Garage (HHW drop-off day)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Brecksville Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners).", "Bentleyville Service Department (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Hunting Valley Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Pepper Pike Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Olmsted Township Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Richmond Heights Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (every Saturday in August; automotive only, 20 in. or less, no rims); household hazardous waste every Saturday in January and July (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Linndale Village Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); every Monday: household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Bratenahl Village Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Orange Village Service Department (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Brook Park Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); rechargeable batteries; household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Bay Village Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint, ammunition, medical waste, or smoke detectors.", "Euclid Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "North Olmsted Service Garage (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint.", "Westlake Service Center (HHW drop-off)": "computer equipment including cell phones (no TVs); scrap tires (20 in. or less, no rims); household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners); no latex paint."}, "note_append": {"Warrensville Heights Service Garage (HHW drop-off)": " Warrensville Heights has a special seasonal collection for computer equipment; call the Service Garage for details. No TVs accepted."}, "thin": {"North Seattle HHW Facility": {"hours": "Sun–Tue 9am–5pm; closed July 4, Thanksgiving Day, Christmas Day, and New Year’s Day", "fees": "Free", "notes": "King County residents; no appointment. Haz Waste Help Line 206-296-4692 (Monday–Saturday 9am–5pm except holidays). Quantity limits apply; see King County’s official accepted-items list.", "accepts": "Adhesives and caulks, antifreeze, automotive products, batteries (lead-acid, alkaline, button, rechargeable), fluorescent lights, gasoline, household cleaners, lawn and garden products, marine flares, mercury products, motor oil, oil-based paints and stains, paint thinner and other solvents, pesticides, pool and spa chemicals, and propane and butane tanks (up to 8 gallons, 5 items max). Not accepted: appliances, asbestos-containing materials, electronics, TVs and computers, empty containers, electric vehicle batteries, explosives, medical sharps, medicines, smoke detectors, Styrofoam, tires, or latex paint (King County directs latex paint to PaintCare drop-off sites)."}, "South Seattle HHW Facility": {"hours": "Thu–Sat 9am–5pm; closed July 4, Thanksgiving Day, Christmas Day, and New Year’s Day", "fees": "Free", "notes": "King County residents; no appointment. Located next to the transfer station. Haz Waste Help Line 206-296-4692 (Monday–Saturday 9am–5pm except holidays). Quantity limits apply; see King County’s official accepted-items list.", "accepts": "Adhesives and caulks, antifreeze, automotive products, batteries (lead-acid, alkaline, button, rechargeable), fluorescent lights, gasoline, household cleaners, lawn and garden products, marine flares, mercury products, motor oil, oil-based paints and stains, paint thinner and other solvents, pesticides, pool and spa chemicals, and propane and butane tanks (up to 8 gallons, 5 items max). Not accepted: appliances, asbestos-containing materials, electronics, TVs and computers, empty containers, electric vehicle batteries, explosives, medical sharps, medicines, smoke detectors, Styrofoam, tires, or latex paint (King County directs latex paint to PaintCare drop-off sites)."}, "South Wake HHW Facility": {"hours": "Mon–Sat 8am–4pm", "notes": "Open to Wake County residents only. Tape terminals of lithium batteries. Fluorescent tubes limited to 12 and should be brought in a box. Fuel must be in a pourable container no larger than 5 gallons. Latex paint has a 10-gallon limit (consolidate cans; rusted or dried-out cans go in regular trash). Propane tanks up to 20 lb only.", "accepts": "Batteries (non-rechargeable alkaline and household batteries; lead-acid, limit 6, including vehicle, boat and motorcycle; rechargeable lithium-ion from phones, devices, power tools, toys and 12-volt batteries — tape terminals of lithium batteries); chemicals (acids, ammonia, bases, bleach, chlorine, corrosive cleaners, degreasers, fertilizers, herbicides, pesticides, fungicides, insecticides, engine cleaners, photographic chemicals, pool and spa chemicals, poisons, solvents, weed killers); dry-chemical fire extinguishers; flammables (gasoline, fuel oil, kerosene, lighter fluid, mineral spirits, paint thinners and diesel fuel, in a pourable container no larger than 5 gallons); fluorescent bulbs and CFLs (tubes limited to 12, in a box); mercury thermometers and mercury switches from thermostats; oil-based paints, lacquers, varnishes, polishers, finishes, spray paints, stains and solvents; latex paint (10-gallon limit); propane tanks up to 20 lb."}, "Hennepin County Drop-off – Bloomington": {"hours": "Tue–Sat 9am–5pm; closed Memorial Day, Juneteenth, Independence Day, Labor Day, Thanksgiving Day, Christmas Day, and New Year’s Day", "fees": "Tires $5 each (with or without rims, less than 4 feet in diameter, no bicycle tires; up to 16 per load and 32 per household per year); TVs, computer monitors and laptops $10 each; large appliances $15 each. Mattresses and box springs ($25 each) are accepted at the Brooklyn Park Transfer Station only, not at this Bloomington facility.", "notes": "HHW is accepted from households in Hennepin, Anoka, Carver, Dakota, Ramsey, Scott and Washington counties; residents of Sherburne and Wright counties are not eligible. Proof of residency (such as a driver’s license or utility bill) is required. Transport HHW in sealed, labeled containers of 5 gallons or less, upright in a plastic-lined box. Residents should remain in their vehicles unless staff directs otherwise. Cardboard at this site is limited to one pickup-truck load per visit, in pieces 3 feet by 3 feet or smaller. Call 612-348-3777 or check the Green Disposal Guide before you go. A Free Product Center is on site; as of the official page, the Bloomington reuse shop was temporarily closed for construction beginning May 18, while the drop-off facility remains open.", "accepts": "Household hazardous waste and problem materials including paint, stain, varnish, solvents and driveway sealer (five-gallon pails limited to three per year); pesticides; fluorescent bulbs (limit 25 per year); aerosols; pool chemicals; mercury thermometers and thermostats; oil filters; automotive fluids; motor oil in containers of 5 gallons or less; gas, fuels and other fluids in containers of 5 gallons or less (cans are left at the facility); batteries of all types (bag household batteries or tape the terminals); needles and sharps (follow the county’s preparation guide); electronics (computer peripherals, audio and video equipment, phones and rechargeable products; TVs, monitors and laptops for a fee; limit of five of the same electronics type per year); tires for a fee (under 4 feet, no bicycle tires). Recycling and organics are also accepted under county rules. Not accepted: garbage, ammunition, asbestos, business hazardous waste, carpet, concrete or asphalt, construction materials, empty gas cans, explosives, furniture, infectious waste, medicines, non-reusable textiles, remodeling debris, wood, or yard and tree waste. Mattresses are not accepted at this site."}, "Hennepin County Drop-off – Brooklyn Park": {"hours": "Tue–Sat 9am–5pm; closed Memorial Day, Juneteenth, Independence Day, Labor Day, Thanksgiving Day, Christmas Day, and New Year’s Day", "fees": "Tires $5 each (with or without rims, less than 4 feet in diameter, no bicycle tires; up to 16 per load and 32 per household per year); TVs, computer monitors and laptops $10 each; large appliances $15 each. Mattresses and box springs are $25 each at the Brooklyn Park Transfer Station only.", "notes": "HHW is accepted from households in Hennepin, Anoka, Carver, Dakota, Ramsey, Scott and Washington counties; residents of Sherburne and Wright counties are not eligible. Proof of residency (such as a driver’s license or utility bill) is required. Transport HHW in sealed, labeled containers of 5 gallons or less, upright in a plastic-lined box. Residents should remain in their vehicles unless staff directs otherwise. Call 612-348-3777 or check the Green Disposal Guide before you go. A Free Product Center is on site for usable leftover products.", "accepts": "Household hazardous waste and problem materials including paint, stain, varnish, solvents and driveway sealer (five-gallon pails limited to three per year); pesticides; fluorescent bulbs (limit 25 per year); aerosols; pool chemicals; mercury thermometers and thermostats; oil filters; automotive fluids; motor oil in containers of 5 gallons or less; gas, fuels and other fluids in containers of 5 gallons or less (cans are left at the facility); batteries of all types (bag household batteries or tape the terminals); needles and sharps (follow the county’s preparation guide); electronics (computer peripherals, audio and video equipment, phones and rechargeable products; TVs, monitors and laptops for a fee; limit of five of the same electronics type per year); tires for a fee (under 4 feet, no bicycle tires). Recycling and organics are also accepted under county rules. Mattresses and box springs are accepted at the Brooklyn Park Transfer Station only. Not accepted: garbage, ammunition, asbestos, business hazardous waste, carpet, concrete or asphalt, construction materials, empty gas cans, explosives, furniture, infectious waste, medicines, non-reusable textiles, remodeling debris, wood, or yard and tree waste."}, "MMSD South Drop Off Center": {"hours": "Thu–Sat 7am–3pm; 2026 closed days: Jan. 1, Apr. 3, Jun. 19, July 4, Nov. 26, Nov. 27, Dec. 24, Dec. 25, and Jan. 1, 2027", "notes": "Milwaukee County households only. No businesses, contractors, schools, churches, non-profits, or government agencies. Stay in your vehicle; put items in the trunk or as close to the hatchback as possible. Gas cans used to transport old gas or gas/oil mixtures are returned. Phone (414) 225-2066.", "accepts": "Household hazardous waste from Milwaukee County homes and apartments, including automotive fluids (antifreeze, brake fluid, gasoline, oil and oil filters, transmission fluid and related products); latex paint (limit 20 gallons per visit) and non-latex paint (no limit); paint thinner, solvents, adhesives, driveway sealer and varnish; household cleaners, pesticides, pool chemicals, fertilizers and mercury thermometers and thermostats; button, lithium-ion, rechargeable and reusable batteries (car batteries are not accepted); fluorescent tubes (limit 20 per visit), CFLs, LEDs and holiday lights; and 1-lb and 20-lb propane tanks at no additional charge. Not accepted: ammunition, compressed gas cylinders, car batteries, clothes dryers, computers, containers larger than 15 gallons, explosives, fire extinguishers, fireworks, helium tanks, marine flares, medical waste, microwaves, oxygen tanks, prescription drugs, radioactive wastes, refrigerators, sharps/needles, smoke detectors, stereos, televisions, or tires of any type. Asbestos is accepted only at the Menomonee Falls collection center (limit two contractor-sized bags, triple bagged), not at this site."}, "MMSD 13th Street Drop Off": {"hours": "Tue 11am–6pm; Sat 8am–2pm; 2026 closed days: May 23, July 4, Sept. 5, Nov. 28, and Dec. 26", "notes": "Milwaukee County households only. No businesses, contractors, schools, churches, non-profits, or government agencies. Stay in your vehicle; put items in the trunk or as close to the hatchback as possible. Gas cans used to transport old gas or gas/oil mixtures are returned. Phone (414) 225-2066.", "accepts": "Household hazardous waste from Milwaukee County homes and apartments, including automotive fluids (antifreeze, brake fluid, gasoline, oil and oil filters, transmission fluid and related products); latex paint (limit 20 gallons per visit) and non-latex paint (no limit); paint thinner, solvents, adhesives, driveway sealer and varnish; household cleaners, pesticides, pool chemicals, fertilizers and mercury thermometers and thermostats; button, lithium-ion, rechargeable and reusable batteries (car batteries are not accepted); fluorescent tubes (limit 20 per visit), CFLs, LEDs and holiday lights; and 1-lb and 20-lb propane tanks at no additional charge. Not accepted: ammunition, compressed gas cylinders, car batteries, clothes dryers, computers, containers larger than 15 gallons, explosives, fire extinguishers, fireworks, helium tanks, marine flares, medical waste, microwaves, oxygen tanks, prescription drugs, radioactive wastes, refrigerators, sharps/needles, smoke detectors, stereos, televisions, or tires of any type. Asbestos is accepted only at the Menomonee Falls collection center (limit two contractor-sized bags, triple bagged), not at this site."}, "Haz Bin": {"hours": "Tue–Sat 9:30am–4pm", "fees": "Free for Louisville/Jefferson County residents", "notes": "Residents of Louisville/Jefferson County only; hazardous waste from businesses is not accepted. Do not put chemicals in trash bags. 2026 holiday closings on the official page: closed New Year’s Day, Derby Day, Juneteenth, Independence Day, Thanksgiving Day, the day after Thanksgiving, and Christmas Day; closes at 1 p.m. on Oaks Day, the day before Thanksgiving, the Saturday after Thanksgiving, and Christmas Eve. Habitat ReStore at 4044 Taylorsville Road accepts new, unopened paint with a complete label (no used or opened paint, stains, or chemicals).", "accepts": "Household hazardous materials including asbestos floor tiles (less than 25 lbs), automotive fluids, batteries (auto, household and rechargeable), cleaners, driveway sealers, fertilizers, fire extinguishers, fluorescent and LED bulbs, Freon, furniture polishes and waxes, gasoline (including boat gas), hearing-aid and watch batteries, kerosene, lawn and garden hazardous chemicals (container must be left at the Haz Bin), mercury thermometers and thermostats, metal polishes and rust removers, mildew removers, mineral spirits/turpentine, mothballs, nail polish and removers, oil-based or lead paint, oven and drain cleaners, pesticides, herbicides, fungicides and insecticides (container must be left at the Haz Bin), propane tanks (grill and camping size), smoke detectors, solvents and degreasers, spray paint, swimming pool chemicals, vapes and e-cigarettes, varnishes and stains, and wood preservatives. Not accepted: items from businesses; containers larger than 5 gallons or 40 pounds; more than 25 lbs of asbestos; helium tanks; ammunition; expired medication; or latex paint."}, "Shelby County HHW Facility": {"hours": "Tue, Thu, Sat 8am–1pm; 2026 holiday closings: Jan. 1, July 4, Thanksgiving Day (Nov. 26), and Christmas (listed on the official 2026 schedule as Thursday, Dec. 24)", "notes": "Shelby County residents only (you will be asked for a car tag and zip code). An exception is made for members of the military, who are not required to present a Shelby County tag. Items should be brought in a clear tote or box. No commercial or business waste. Limit 100 pounds per vehicle every 30 days. Electronics limit: one monitor, one keyboard, and one computer per family every 30 days. Phone (901) 222-7729.", "accepts": "Household hazardous waste from residential homes, including oil-based paint. Latex paint is not accepted (dry it and place it in regular trash). Computer screens, monitors and keyboards are accepted. Televisions and scrap metals are not accepted."}, "Rooney Road Recycling Center": {"hours": "Wed & Sat 8am–2pm, by appointment", "notes": "Open year-round, Wednesday and Saturday 8am–2pm, by appointment only. Residential customers schedule online; non-residential entities (VSQGs) should call 303-316-6262. The operator says most household hazardous waste is accepted and points to its Accepted Items and Pricing pages for the current list and fees (those pages were not available when this listing was checked on Nov. 26, 2026).", "accepts": "Most household hazardous waste (see the operator’s Accepted Items page for the current list and the Pricing page for fees)."}, "Republic Services HHW – Henderson": {"hours": "Wed–Sat 9am–1pm on scheduled dates", "notes": "HHW drop-off is listed Wednesday–Saturday 9am–1pm at the Henderson Transfer Station, 560 Cape Horn Dr., Henderson, NV 89011. The transfer station itself is listed Monday–Sunday 7am–3pm. Phone 702.599.5768. Call for current rates and the list of accepted and unaccepted materials. The operator’s HHW calendar on the official page was still labeled 2025 when this listing was checked on Nov. 26, 2026, so confirm dates on the official page before you go.", "accepts": "Household hazardous waste (call 702.599.5768 for the current list of accepted and unaccepted materials and rates)."}}}')
for m in M:
    for f in m["facilities"]:
        n=f["name"]
        if n in CUY_CONTENT_FIX["accepts"]:
            f["accepts"]=CUY_CONTENT_FIX["accepts"][n]
            if n in CUY_CONTENT_FIX["note_append"] and CUY_CONTENT_FIX["note_append"][n] not in (f.get("notes") or ""):
                f["notes"]=(f.get("notes") or "").rstrip(".")+"."+CUY_CONTENT_FIX["note_append"][n]
            f["checked"]=D26B
        if n in CUY_CONTENT_FIX["thin"]:
            f.update(CUY_CONTENT_FIX["thin"][n])
            f["checked"]=D26B

# --- Nov 27 2026 daily pass additions (each verified against cited official source on 2026-11-27) ---
D27="2026-11-27"
add("Cleveland",
  F("Middleburg Heights Service Department (computers, tires & HHW)","7375 Engle Road, Middleburg Heights, OH",
    "Computer equipment and scrap tires: year-round, Wed & Fri 8am–3pm. HHW (2026): Sat Apr 25 9am–noon; Fri Aug 14 and Fri Oct 30 8am–3pm. All 2026 HHW dates have passed; the District has not posted 2027 dates yet",
    CUYM.format("middleburg-heights"),
    "Year-round: computer equipment including cell phones (no TVs); "+CUYTIRE+"; clean, dry, flattened cardboard. Seasonal: "+CUYACC,
    "HHW free (Cuyahoga County HHW program); fees for computers and tires not stated by source",
    "City of Middleburg Heights Service Department. Shredding events in 2026 were June 6, Aug 15 and Nov 7 (all held). "+CUYCALL+CUY,D27),
  F("Medina County Recycling Center (specialty waste & HHW drop-off)","8730 Lake Road, Seville, OH 44273",
    "Specialty waste and HHW (including tires and electronics): Mon & Wed 8am–4:30pm; Sat 7am–noon. Trash and recycling: Mon–Fri 7:30am–4:30pm; Sat 7am–noon. Closed Sundays and New Year's Day, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas",
    "https://recyclemedinacounty.com/accepted-items/",
    "Household hazardous waste (aerosol cans, antifreeze, household cleaners, pesticides, oil-based paint, liquid latex paint, used motor oil); batteries (button-cell, coin, lithium, nickel-cadmium, nickel-metal hydride, lithium-ion, lead-acid); electronics (computer monitors, computer towers and hard drives, televisions, UPS battery backups, toner and ink cartridges); passenger, light-truck, oversized pickup and racing tires off the rim (no agricultural or semi tires); window air conditioners and other appliances with Freon. Not accepted: ammunition, asbestos",
    "Tires $2.50 each (passenger and light truck), $13 each (oversized pickup and racing); computer monitors, computer towers and TVs $5 each; window air conditioners $10 each; aerosol cans, antifreeze, household cleaners and pesticides no charge. Cash or check only",
    "Run by the Medina County Solid Waste District (Medina County Recycling Center), which says it serves residents of Medina County. Specialty waste is not accepted from businesses (per the Ohio EPA). Ten-item limit per vehicle (multiple items boxed together count as one; call if you have more than ten), and ten or fewer tires per visit. Enter at the Residential Entrance and go to Door “N” on the south side of the building. (330) 769-0289",D27),
  F("Lake County Solid Waste Facility (e-waste, tires & Saturday HHW)","2039 Blase Nemeth Road, Painesville, OH 44077",
    "Mon–Fri 7am–3:30pm; Sat 9am–1pm (Saturdays for Lake County residents only). E-waste: all operating hours. Universal waste (household hazardous waste): Sat 9am–1pm only",
    "https://www.lakecountyohio.gov/utilities/community-recycling-options/",
    "E-waste: all residential electronics, including computers, laptops, tablets, hard drives, mice, keyboards, modems, routers, cables, printers, scanners, copiers, phones, TVs and monitors, and most other items that plug in or take batteries (not major appliances). Tires without rims (car and pickup up to 20 in., semi, tractor and agricultural; 6 max.). Saturdays, Lake County residents only: aerosol cans, antifreeze, motor oil and other automotive lubricants, lithium-ion, NiCad, lead-acid and alkaline batteries, fertilizer, fluorescent bulbs, mercury thermometers, thermostats and switches, oil-based paints and stains, solvents, paint thinners and strippers, pesticides, household cleaners and pool chemicals. Not accepted: latex paint (dry it and put it in the trash), propane and acetylene tanks, fire extinguishers, gasoline, kerosene, ammunition, medical waste",
    "E-waste free except TVs and monitors ($5 each for 27 in. or smaller; $10 each for larger, projection and console TVs); tires $3 each (car and pickup), $5 each (semi), $15 each (tractor and agricultural); Saturday universal waste free; trash from $5 (car load) or $10 (pickup load)",
    "Operated by the Lake County Department of Utilities, Solid Waste Division (county landfill). Check in at the scale house window. Universal waste is for Lake County residents only, no businesses. All vehicles must be tarped; no commercial trucks or trailers on Saturdays. Tire and trash fees from the Solid Waste Division page: https://www.lakecountyohio.gov/utilities/solid-waste-division/. (440) 350-2644",D27))
add("Honolulu",
  F("Pacific Commercial Services (e-waste drop-off, Kapolei)","91-254 Olai Street, Kapolei, HI 96707",
    "1st Wednesday of each month 8am–4pm; call to schedule an appointment",HDOH,HDACC,"",
    "Listed by the Hawaii State Department of Health as an Oahu (City & County of Honolulu) collection location for covered electronic devices. The DOH listing also says “Collection Service starts at $400.00 (complete forms on website)”. (808) 545-4599",D27))
add("Richmond",
  F("Charles City County Munford Road Convenience Center","15000 Munford Road, Providence Forge, VA 23140",
    "Mon, Wed, Fri & Sat 7am–5pm; Tue & Thu 9am–7pm; closed Sun and on New Year's Day, Easter, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas (times subject to change without notice)",
    "https://charlescityva.us/514/Waste-Management-Convenience-Centers",
    "Used motor oil and used antifreeze (residential only, 5 gallons or less; other fluids and oil filters not accepted); lead-acid batteries; household trash; recyclables (cardboard, mixed paper, #1 and #2 narrow-neck plastic bottles, aluminum and steel cans, glass bottles and jars); appliances with liquids drained; push mowers and weed eaters (motors stripped and drained); latex paint only when dried out in the can. Not accepted: oil-based paints and solvents. For tires, CVWMA points residents to tire retailers or the county's annual Tire Amnesty Day; for electronics, to CVWMA electronics recycling events",
    "No cost to Charles City residents; fees may apply for Freon removal from appliances",
    "Charles City County resident site, one of three county convenience centers. To use it you need a current Charles City County vehicle sticker, a letter from the Director of Public Utilities, or a refuse sticker or permit. Materials from CVWMA's Recycling in Charles City page: https://cvwma.com/recycling/charles-city-2/. County 804-652-4701",D27))
# Re-verified against the official page on 2026-11-27 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA Dec 5, DC Dec 12 on DPW's Eventbrite list, Chesterfield Mar 13 and Oct 30, 2027). Hopewell fee sheet re-read for the cell-phone answer.
REVERIFIED27={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)","Hopewell Citizen's Convenience Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED27: f["checked"]=D27

# --- Nov 28 2026 daily pass additions (each verified against cited official source on 2026-11-28) ---
D28="2026-11-28"
add("Cleveland",
  F("Lorain County Collection Center (HHW, tires & electronics)","540 South Abbe Road, Elyria, OH 44035",
    "Mon 9am–3pm; Wed noon–6pm; Sat 9am–3pm (subject to change). Holiday closures listed by the county include Sat Nov 28, Wed Dec 23, Sat Dec 26 and Wed Dec 30, 2026, and Sat Jan 2, 2027",
    "https://www.loraincountyohio.gov/184/Lorain-County-Collection-Center",
    "Household hazardous waste (residential only): acids and bases, adhesives, aerosol cans, vegetable oils, auto fluids (antifreeze, brake, hydraulic, power steering and transmission fluid, used oil and filters), batteries (button, lithium, rechargeable, lead-acid automotive), fuels, herbicides, pesticides and fertilizers, household cleaners, latex paint, paint thinner, MAPP gas and propane cylinders under 33 lb, mercury devices, pool chemicals, smoke detectors, solvents and sealers. Tires (residential only): automobile, bicycle or motorcycle tires up to 20 in. rim diameter. Electronics (residential and business): computers, TVs and monitors, cell phones, printers, hard drives, phones, radios, speakers, streaming devices, microwave ovens (the only appliance accepted) and more. Fluorescent bulbs and ballasts; general recyclables. Not accepted: appliances other than microwaves, air conditioners, dehumidifiers, ammunition and fireworks, asbestos, compressed gas cylinders, construction debris, prescription medications, sharps, tires over 20 in., trash",
    "",
    "Run by the Lorain County Solid Waste Management District. For Lorain County residents, businesses and organizations only; bring a valid driver's license or other ID to verify Lorain County residency. Businesses and organizations may bring only electronics, fluorescent bulbs and general recyclables (no hazardous waste, per the Ohio EPA). It is illegal to transport more than 10 tires at a time. Call to schedule an appointment for large loads. Accepted materials from the county's Collection Center Flyer 2026 (updated August 2026): https://www.loraincountyohio.gov/DocumentCenter/View/6155. (440) 329-5440",D28),
  F("Geauga Collection Facility (HHW, electronics & appliances)","12685 Merritt Road, Chardon, OH 44024",
    "Fridays 10am–3pm, year-round; closed on government holidays. The 2026 once-a-month Saturday openings (May–October) have all passed",
    "https://startrecycling.com/collection-facilities/",
    "Household hazardous waste: cleaning products, pesticides, flammables (gasoline, diesel, kerosene, lighter fluid), propane cylinders, lawn and garden chemicals, antifreeze, brake and transmission fluid, lead-acid car batteries, used and new motor oil and filters, oil-based paint, aerosol paint, paint thinner, stripper, varnish and other workshop supplies, single-use and rechargeable batteries, fluorescent bulbs and CFLs, mercury items, cooking oil, fire extinguishers. Electronics: TVs and monitors, computers, laptops and tablets, printers, cell phones, game consoles, cords, vacuums, power tools, small household appliances. Appliances, including refrigerators, freezers, air conditioners and other Freon appliances. Foam (Styrofoam). Not accepted: latex paint, tires, medical waste, joint compounds, acetylene or unknown tanks, drums, trailer loads, business waste",
    "Free (the District says all items are accepted free of charge)",
    "Geauga-Trumbull Solid Waste Management District drive-thru facility: Geauga and Trumbull County residents only, no business waste; stay in your vehicle and staff unload. Containers 5 gallons or smaller; 3 televisions per day. The District does not take tires at either facility; it funds community tire collections instead. Accepted items from the District's Acceptable Waste page: https://startrecycling.com/acceptable-waste/. 330-675-2673 or 800-707-2673",D28))
add("Richmond",
  F("Dinwiddie Convenience Center","13542 Boydton Plank Road, Dinwiddie, VA 23841",
    "Mon–Sat 7am–7pm; Sun 1–7pm",
    "https://www.dinwiddieva.us/365/Waste-Management",
    "Household trash; batteries; tires (four per person per day, must be clean; no rims, no equipment or tractor tires); clothing and shoes; metal; used motor oil; electronics; furniture and appliances; recyclables. Not accepted: hazardous materials, propane and other pressurized tanks, dead animals, stumps, campers, boats, trailer loads",
    "Residential waste disposal is free for county residents",
    "Dinwiddie County manned convenience center. The county lists one set of accepted items for its convenience centers; it does not list items center by center. Hazardous materials are not taken by Waste Management; the county's Cooperative Extension Services sponsors an annual disposal event. Construction debris and commercial waste go only to the main center on Wheeler's Pond Road ($45/ton). Hours from the county facility page: https://www.dinwiddieva.us/Facilities/Facility/Details/Dinwiddie-Convenience-Center-4. Landfill 804-469-4545",D28))
add("New Orleans",
  F("Jefferson Parish Landfill (Citizens' Dump Area)","5800 Highway 90 West, Waggaman, LA 70094",
    "Mon–Sat 6am–5pm; Sun 6am–noon",
    "https://www.jeffparish.gov/1338/Jefferson-Parish-Landfill",
    "Household garbage and trash from Jefferson Parish residences and small businesses (residents use the containers at the Citizens' Dump Area ramp). Not accepted: discarded appliances, tires, used automotive fluids, used cooking oil, lead-acid batteries, e-waste and residential recycling (Jefferson Parish sends these to its Metairie or Marrero drop-off sites)",
    "Residents: two free loads per day. Commercial waste (including small businesses, churches, schools and non-primary-residence property) pays a commercial disposal fee, $5 minimum, credit card or check only (no cash)",
    "Jefferson Parish landfill; contact Jefferson Parish Environmental Affairs. Commercial users may need to use the contractor's scale house next door at 2000 South Kenner Avenue, Waggaman. Commercial vehicles and truck-and-trailer combinations are generally limited to 35 feet. 504-436-0152",D28))
# Chicago HCCRF: the old /hccrf/ short link now redirects to a general DOE page; the City's current HCCRF page
# (re-read 2026-11-28; hours and accepted items unchanged) replaces it as the source.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Household Chemicals & Computer Recycling Facility" and m["city"]=="Chicago":
            f["source"]="https://www.chicago.gov/city/en/depts/env/supp_info/environmental-permitting-and-inspection/hccrf.html"; f["checked"]=D28

# --- Nov 29 2026 daily pass additions (each verified against cited official source on 2026-11-29) ---
D29="2026-11-29"
CUYCALL29=CUYCALL[0].upper()+CUYCALL[1:]
add("Cleveland",
  F("Brooklyn Heights Service Garage (computers, tires & batteries)","233 Tuxedo Avenue, Brooklyn Heights, OH",
    "Computer equipment, scrap tires and rechargeable batteries: year-round, Mon–Fri 7am–2:30pm",
    CUYM.format("brooklyn-heights"),
    "Year-round: computer equipment including cell phones (no TVs); scrap tires (automotive only, 20 in. or less, no truck tires, no rims); rechargeable batteries; holiday lights; campaign signs",
    "",
    "Village of Brooklyn Heights Service Garage. Household hazardous waste (no latex paint) and large appliances are collected curbside on Fridays instead of at a drop-off; call the Service Garage for details. "+CUYCALL29+"Service Department (216) 351-0131",D29),
  F("East Cleveland Service Department (scrap tires)","1610 Eddy Road, East Cleveland, OH",
    "Scrap tires: Mon–Fri 7:30am–4pm",
    CUYM.format("east-cleveland"),
    "Scrap tires (automotive only, 20 in. or less, no rims). The city service garage also has the city's recycling drop-off bins (cans, cardboard, cartons, cups, glass bottles and jars, paper, plastic bottles, jugs and tubs, clear plastic clamshells)",
    "",
    "City of East Cleveland service department; East Cleveland has no curbside recycling, so recycling goes to the drop-off bins here. "+CUYCALL29+"Service Department (216) 681-2419",D29),
  F("Shaker Heights Public Works (tires, batteries & HHW days)","15600 Chagrin Boulevard, Shaker Heights, OH",
    "Scrap tires, rechargeable and vehicle batteries, fluorescent bulbs and scrap metal: Sat & Sun 8am–4pm; appliances Saturdays 8am–4pm. Computer equipment (2026): Jan 10–11, Apr 11–12, Apr 18–19, Aug 1–2 and Aug 8–9. HHW (2026): Apr 25–26, May 2–3, Sep 19–20 and Sep 26–27, 8am–4pm. All 2026 computer and HHW dates have passed; no 2027 dates are posted yet",
    CUYM.format("shaker-heights"),
    "Weekends: scrap tires (automotive only, 20 in. or less, no rims); rechargeable and vehicle batteries; fluorescent bulbs; scrap metal; campaign signs; appliances (Saturdays). On listed dates: computer equipment including cell phones (no TVs) and "+CUYACC.lower()[0]+CUYACC[1:],
    "HHW free (Cuyahoga County HHW program); other fees not stated by source",
    "City of Shaker Heights Public Works Department; residents only. Per the District's HHW page, HHW drop-offs do not take latex paint, batteries, fluorescent bulbs or business waste; Shaker Heights takes batteries and bulbs at its separate weekend drop-off. HHW program details: "+CUYU.format("shaker-heights")+". Service Department (216) 491-1490",D29))
add("Honolulu",
  F("T&N Computer Recycling (Kapahulu Avenue)","548 Kapahulu Avenue, Honolulu, HI 96815",
    "Mon–Fri 9:15am–4:45pm; Sat 8am–3:30pm; closed for lunch 12:30–1pm",HDOH,HDACC,
    "Free drop-off (T&N lists its drop-off sites as free)",
    "Listed by the Hawaii State Department of Health as an Oahu collection location for covered electronic devices. T&N's own drop-off page says it takes all TVs and listed electronics in the bins, but no batteries of any kind (UPS backups with the battery in the unit are accepted), no hazardous materials, packaging, cardboard boxes, trash, or AC and refrigeration units: https://www.tncomputerrecycling.com/gallery. (808) 371-0281",D29),
  F("T&N Computer Recycling (North King Street)","693 North King Street, Honolulu, HI 96817",
    "Mon–Fri 9:15am–4:45pm; Sat 8am–3:30pm; closed for lunch 12:30–1pm",HDOH,HDACC,
    "Free drop-off (T&N lists its drop-off sites as free)",
    "Listed by the Hawaii State Department of Health as an Oahu collection location for covered electronic devices. T&N's own drop-off page says it takes all TVs and listed electronics in the bins, but no batteries of any kind (UPS backups with the battery in the unit are accepted), no hazardous materials, packaging, cardboard boxes, trash, or AC and refrigeration units: https://www.tncomputerrecycling.com/gallery. (808) 371-0281",D29))
# Re-verified against the official page on 2026-11-29 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA Dec 5, DC Dec 12 on DPW's Eventbrite list, Chesterfield Mar 13 and Oct 30, 2027).
REVERIFIED29={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED29: f["checked"]=D29

# --- Nov 30 2026 daily pass additions (each verified against cited official source on 2026-11-30) ---
D30="2026-11-30"
add("New Orleans",
  F("Liberty Tire Recycling – New Orleans (formerly Colt Scrap Tire Center)","9300 Old Gentilly Road, New Orleans, LA 70127",
    "Mon–Fri 7am–3pm",
    "https://nola.gov/tire-shop-regulations/",
    "Waste tires. The City says drop-offs of up to 20 tires at a time are accepted from people who are not licensed tire transporters; more than 20 at one time only from LDEQ-permitted transport vehicles with the required manifests",
    "",
    "The City of New Orleans names Colt Scrap Tire Center at this address as the licensed, legal place to dispose of waste tires and says to contact the facility for hours and fees (City page last updated Aug 29, 2022). Colt, Inc. is now part of Liberty Tire Recycling, which lists its New Orleans Recycling Facility and Office at 9300 Old Gentilly Rd. with hours Mon–Fri 7am–3pm: https://libertytire.com/Colt-Inc-is-now-Liberty-Tire/. Orleans Parish residents can also take up to 5 tires to the City's Recycling Drop-Off Center on Saturdays. (800) 259-8311",D30),
  F("Kenner Drop-Off Site for Bulk Waste","1803 24th Street, Kenner, LA 70062",
    "Sat & Sun 9am–3pm; no weekday drop-offs",
    "https://www.kenner.la.us/345/Drop-Off-Site-for-Bulk-Waste",
    "Bulky waste: furniture and mattresses, appliances (refrigerator doors removed), scrap metal, minor residential construction debris (small quantities only, no contractor loads), yard waste, rugs, carpets, doors, toilets, sinks. Electronics (TVs, computers, printers) only if allowed; check with the site. Not accepted: hazardous waste (paint, oil, chemicals, batteries, pesticides), tires, medical waste or sharps, large contractor or commercial construction debris, gas tanks or equipment with fluids still inside",
    "",
    "City of Kenner drop-off site for Kenner residents; residency is verified on arrival, so arrive early to allow time to unload. City of Kenner (504) 468-7240",D30))
add("Cleveland",
  F("RET3 Job Corp. (electronics drop-off)","1814 East 40th Street, Cleveland, OH 44103",
    "Weekdays 8am–3pm (entrance on East 39th Street, rear of the building)",
    "https://ret3.org/donate/",
    "Computers and laptops, tablets and e-readers, monitors (CRT, LCD, LED), keyboards, mice, cords and other peripherals, printers, cell phones, telecom and networking equipment, servers, video games, stereo equipment, electronic equipment batteries, accessories and cables, ink and toner cartridges, DVD/CD players, cable boxes, media players. Not accepted: all televisions, household appliances, paint or oil, medical electronics, mercury-containing items, ballasts, light bulbs, smoke detectors, Freon appliances",
    "CRT monitor drop-off incurs a recycling fee; other fees not stated by source",
    "Nonprofit R2- and RIOS-certified electronics recycler and refurbisher. Donations are welcome from individuals and businesses. The Cuyahoga County Solid Waste District sends the computer and cell-phone drop-off bins at its Garfield Heights office to RET3 (https://cuyahogarecycles.org/what_we_accept/). (216) 361-9991",D30))
add("Honolulu",
  F("Waimānalo Gulch Sanitary Landfill","92-460 Farrington Highway, Kapolei, HI 96707",
    "Daily 7am–4:30pm (closed Christmas and New Year's Day)",
    "https://www.honolulu.gov/env/ref/landfill/",
    "Residents: small quantities of inert materials only (e.g. dirt, gravel, sand, concrete, tile); dead animals by scheduled appointment, wrapped or covered. Not accepted: combustible waste, bulky items, tires, auto batteries, appliances or scrap metal (take these to a City convenience center or transfer station)",
    "",
    "City and County of Honolulu landfill. Residents are limited to two loads per day and up to four loads per week; a vehicle hauling a full trailer counts as two loads. Businesses and commercial waste haulers must have an account with the City. Call (808) 668-2985 ext. 110 to schedule dead animal disposal. Entrance just past the Ko Olina off-ramp. (808) 668-2985",D30),
  F("PVT Landfill (construction & demolition debris)","87-2020 Farrington Highway, Waianae, HI 96792",
    "Mon–Fri 7am–3:30pm; last loads on the scale between 1:30pm and 3pm depending on load type; closed weekends and listed holidays",
    "https://pvtland.com/information/",
    "Construction and demolition debris only, pre-approved by PVT: concrete, hollow tile, asphalt, wood, glass, masonry, roofing, siding, plaster, dirt, rock and brush. Not accepted: household waste and household hazardous waste, green waste, tires, batteries, paints and solvents, motor oil and other auto fluids, white goods, mattresses, A/C units, propane tanks, asbestos, boats and other watercraft",
    "",
    "Privately operated C&D landfill (PVT Land Company) serving Oahu only. All materials must be pre-approved: submit PVT's current Request for Clearance form at least 7 days before hauling; dirt loads need soil profile sheets. Entrance about a quarter mile up Lualualei Naval Road off Farrington Highway (first road after the Nanakuli McDonald's). Policies: https://pvtland.com/wp-content/uploads/2026/11/Landfill-Policies-and-Procedures-Final-Nov-2026.pdf. For household rubbish use a City convenience center. (808) 668-4561",D30))
# Rooney Road: the operator's Pricing page (https://www.rooneyroadrecycling.org/pricing) was readable on 2026-11-30.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Rooney Road Recycling Center" and m["city"]=="Denver":
            f["fees"]="Jefferson County residents with proof of residency: $30 co-pay up to 75 lb, then $2.03/lb; out-of-county residents: $127.60 co-pay up to 75 lb, then $2.28/lb. E-waste and TVs $1.91/lb (TVs max $203.35 each). Free: oil and latex house paint products, automotive batteries, motor oil. Businesses (VSQGs): $3.45/lb, $174.40 minimum"
            f["notes"]="Open year-round, Wednesday and Saturday 8am–2pm, by appointment only. Residential customers schedule online; non-residential entities (VSQGs) must call 303-316-6262 to schedule. Paint products up to 5-gallon containers and 200 gallons per visit (spray paint not included); motor oil up to 5-gallon containers. Fees and exceptions: https://www.rooneyroadrecycling.org/pricing"
            f["checked"]=D30
# Re-verified against the official page on 2026-11-30 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA Dec 5, DC Dec 12 on DPW's Eventbrite list, Chesterfield Mar 13 and Oct 30, 2027). No listed event has passed yet.
REVERIFIED30={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED30: f["checked"]=D30

# --- Dec 1 2026 daily pass additions (each verified against cited official source on 2026-12-01) ---
D01="2026-12-01"
ABQ="https://www.cabq.gov/solidwaste/trash-collection/trash-drop-off"
abqacc="Household trash, yard waste and large items from residents and small commercial haulers. Item limits: up to 5 tires (auto/small truck) per customer; 2 appliances with refrigerant intact (1 at Don Reservoir); up to 3 mattresses; up to 5 pallets; 9 cubic feet (2 wheelbarrow loads) of concrete, dirt, rock, gravel or brick; 3 automotive parts (bumpers, fenders, grills only). Not accepted: hazardous waste, medical or infectious waste, dead animals, ammunition or firearms, hot or smoldering waste, construction or demolition debris (including drywall and carpet), roofing, waste with free liquids, fire extinguishers, compressed gas cylinders, roll-off containers, artificial turf, railroad ties, root balls"
abqfee="City residents $5.00 per load (plus tax); non-city residents $12.00 per load (plus tax). Unsecured (untarped) loads: $10.54 per load for city residents and businesses, $24.00 for non-residents. 1 load = 4×8×2 ft. Cash, check, Mastercard, Visa and American Express"
abqnote="City of Albuquerque Solid Waste Management Department convenience center for residents and small commercial haulers. Proof of residency for the city rate: utility bill, driver's license or ID card. Vehicles must be rated under two tons. Over-limit tires, mattresses or pallets go to Cerro Colorado Landfill. Household hazardous waste goes to the City's HHW collection center. Fee and rule changes: https://www.cabq.gov/solidwaste/trash-collection/convenience-center-rule-changes-2026."
add("Albuquerque",
  F("Eagle Rock Convenience Center","6301 Eagle Rock NE, Albuquerque, NM",
    "Daily 8am–5pm; no vehicles admitted after 4:30pm (closed Thanksgiving, Christmas and New Year's Day)",ABQ,abqacc,abqfee,
    abqnote+" Also a recycling drop-off site. Trailers up to 35 ft combined length. North off I-25 and Alameda to Eagle Rock. 505-768-3925",D01),
  F("Don Reservoir Convenience Center","117 114th SW, Albuquerque, NM",
    "Daily 8am–5pm; no vehicles admitted after 4:30pm (closed Thanksgiving, Christmas and New Year's Day)",ABQ,abqacc,abqfee,
    abqnote+" No recyclables accepted; cannot receive refrigerators (one appliance per customer). Trailers up to 30 ft combined length. West of 98th St off West Central Ave. 505-768-3920",D01),
  F("Montessa Park Convenience Center","3512 Los Picaros SE, Albuquerque, NM",
    "Fri–Sun 8am–5pm; no vehicles admitted after 4:30pm (closed only Christmas and New Year's Day)",ABQ,abqacc,abqfee,
    abqnote+" No recyclables accepted. Trailers up to 40 ft combined length. Rio Bravo west to Broadway, south to Bobby Foster Road. 505-768-3930",D01))
add("San Diego",
  F("Miramar Recycling Center","5165 Convoy St, San Diego, CA 92111",
    "Mon–Sat 7am–4:30pm; closed Sunday and New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving and Christmas",
    "https://www.sandiego.gov/environmental-services/recycling/centers/miramarrecycle",
    "Tires (18 in. and under, no rims); e-waste (computer monitors, CPUs, laptops and TVs free; small household electronics and small computer devices such as printers, keyboards and mice for a fee, 49 lb per item); household appliances; cooking oil up to 7.5 gallons; non-CRV glass, ferrous metals, mixed paper and plastic containers; CRV beverage containers for refund",
    "Tires $7 each; small household electronics and small computer devices $0.25 per pound; appliances $12 each ($25 each with CFCs/freon); monitors, CPUs, laptops, TVs and cooking oil free. Pricing subject to change",
    "Operated by Allan Company for the City of San Diego near the Miramar Landfill entrance, north of State Route 52. Call 858-268-8971 to confirm pricing or accepted items. Household hazardous waste goes to the separate HHW Transfer Facility by appointment.",D01))
add("Tucson",
  F("Los Reales Landfill (residential self-haul)","5300 E Los Reales Rd, Tucson, AZ 85756",
    "Mon–Sat 6am–5pm; closed Sundays, New Year's Day, Thanksgiving and Christmas",
    "https://www.tucsonaz.gov/Departments/Environmental-Services/Los-Reales-Sustainability-Campus/Residential-Self-Hauler-Rates",
    "Passenger tires (limit 10); green waste, wooden pallets, mattresses, furniture, rugs, concrete/asphalt, construction debris; refrigerant appliances (fee). Not accepted: explosives, ammunition, regulated hazardous waste, PCBs, universal waste, radioactive materials, bulk liquids, raw septage, intact automobiles, lead-acid batteries, waste oil",
    "Covered load under 2,000 lb $18; covered load over 2,000 lb $38 per ton; uncovered loads +$10; tires $5 each (passenger only, limit 10) plus other fees; refrigerant appliances $20 each; all loads +$2 environmental fee. Card or mobile pay only (Visa, Mastercard, Discover)",
    "City of Tucson's only active landfill, serving Tucson and Pima County residents, businesses and commercial haulers. South of Los Reales Rd at Craycroft Rd (turn south on Craycroft off I-10). The campus also has a neighborhood recycling center and the separate HHW facility. 520-791-4183",D01))
add("Honolulu",
  F("Hawaiian Earth Recycling (green waste & food waste composting)","65-1101 Wilikina Drive, Wahiawā, HI",
    "Mon–Sat 7am–4:30pm; Sun 8am–noon (closed Christmas and New Year's Day)",
    "https://www.honolulu.gov/env/ref/waste-drop-off-locations/",
    "Green waste and food waste for composting (the City's contracted green waste facility)",
    "Businesses are charged a one-time disposal fee or may set up an account",
    "City and County of Honolulu's contracted composting facility, open to businesses and residents. Residents are allowed two loads per day at City disposal sites, including this one. (808) 682-5895",D01))
# Republic Services' 2026 Southern Nevada HHW calendar (https://www.republicservices.com/sites/default/files/legacy_documents/Muni/Southern%20Nevada/2026-HHW-Calendar.pdf, read 2026-12-01)
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Republic Services HHW – Henderson":
            f["accepts"]="Household hazardous waste in structurally sound, sealed containers: paint, oil/gasoline (limit 5 gallons), batteries, pesticide/fertilizer, flammable liquids, aerosol cans, drain and oven cleaners, adhesives, pool chemicals"
            f["notes"]="HHW drop-off is Wednesday–Saturday 9am–1pm on South Valley weeks of Republic Services' rotating 2026 calendar (remaining 2026: Dec 9–12 and Dec 23–26), closed all holidays, at the Henderson Transfer Station. Household waste only: limit 40 lbs dry or 15 gallons liquid; gasoline 5 gallons. Recycling is accepted Monday–Sunday 7am–3pm. Phone 702.599.5768. 2026 calendar: https://www.republicservices.com/sites/default/files/legacy_documents/Muni/Southern%20Nevada/2026-HHW-Calendar.pdf"
            f["checked"]=D01
# Re-verified against the official page on 2026-12-01 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA/Securis Dec 5, DC Dec 12 on DPW's Eventbrite list, Chesterfield Mar 13 and Oct 30, 2027). No listed event has passed yet.
REVERIFIED01={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED01: f["checked"]=D01

# --- Dec 2 2026 daily pass additions (each verified against cited official source on 2026-12-02) ---
D02="2026-12-02"
add("Jacksonville",
  F("Trail Ridge Landfill","5110 U.S. Hwy 301 S, Baldwin, FL",
    "Mon–Fri 6am–7pm; Sat 6am–1pm; closed Sunday",
    "https://www.jacksonville.gov/departments/office-of-administrative-services/solid-waste/disposal-operations",
    "Regular waste (household garbage and building materials), yard waste, tires (passenger car, truck and other) and appliances. Tires and appliances must be declared at the scale house",
    "Mon–Fri: regular waste $30.30/ton, yard waste $25/ton. Saturday residential rate: first 500 lb $1, over 500 lb $30.30/ton. Passenger car tires $1.50 each at the scale house ($13.50 if discarded on the hill); truck tires $10 each; other tires $28 each; appliances $20 each at the scale house. Undeclared tires or appliances carry an additional surcharge",
    "The City of Jacksonville's landfill, run by the Solid Waste Division's Disposal Operations, about 4½ miles south of I-10 off U.S. Hwy 301. Small commercial business accounts may take appliances, tires and building materials to Trail Ridge themselves (City FAQ). (904) 748-6015",D02))
add("Memphis",
  F("Collins Yard Convenience Center","304 Collins St, Memphis, TN 38112",
    "Fri–Sun 9am–3pm",
    "https://www.memphistn.gov/wp-content/uploads/2025/03/Memphis-Clean-City-Guide-2025-for-Web-and-Email.pdf",
    "One load of bulk waste (clutter and debris from home and yard); up to 10 rimless tires per day. Prohibited: fuel tanks/drums, motor oil, hazardous or toxic waste, paint/paint thinner, antifreeze, pool chemicals, commercial waste, pesticides/herbicides, batteries, liquids of any kind, animal carcasses",
    "",
    "City of Memphis Solid Waste convenience center (Memphis City Beautiful Clean City Guide). Memphis residents only; ID required as proof of residency. No commercial haulers, contractors or U-Hauls; single-axle trailers only; one trip per day per citizen or address. Additional or larger tires: Liberty Tire Recycling Center, 3000 Elvis Presley Blvd, (901) 396-5448, for a nominal fee.",D02))
add("Denver",
  F("Blue Star Recyclers (electronics drop-off)","953 Decatur St, Suite C, Denver, CO 80204",
    "Mon–Fri 9am–5pm; Sat 9am–1pm; closed Sunday",
    "https://bluestarrecyclers.org/electronics-recycling/for-residents/",
    "Computers (laptops, desktops), tablets and cell phones; TVs and monitors (flat screen, rear projection and CRT); household electronics (printers, keyboards, DVD and VCR players, stereos, video game players, fax machines, AV equipment); small appliances (microwaves, hair dryers, blenders, vacuums, fans and similar); batteries (most types); light bulbs; documents for shredding; VHS and CD media",
    "Computers, cell phones and tablets free; mixed electronics and LCD/CRT displays $0.79/lb; projection or wooden console displays $0.89/lb; broken CRT displays $1.10/lb; batteries (most types) $5.00/lb, lithium primary $8.50/lb; bulbs $0.50–$3.50; documents $0.50/lb; media $3.00/lb; certificate of data destruction $12.00 each. Items are weighed and priced at drop-off",
    "Nonprofit e-Steward electronics recycler. Denver residents can request the City's E-cycle Coupon (one per household per calendar year) for a discounted rate here; bring the code and proof of address (https://www.denvergov.org/My-Property/Recycle-Compost-Trash/Recycle/Electronic-Recycling). 303-534-1667",D02),
  F("Cherry Creek Recycling and Compost Drop-off","7400 Cherry Creek S Dr, Denver, CO 80231",
    "Tue–Fri 9am–noon and 1–4:30pm; Sat 8am–noon and 1–3pm; closed Sundays, Mondays and City holidays (also closed Dec 25–28)",
    "https://www.denvergov.org/My-Property/Recycle-Compost-Trash/Recycle/Cherry-Creek-Recycling-and-Compost-Drop-off",
    "Household recycling and compost materials (everything accepted in Denver's recycling and compost service), including branches up to 4 ft long and 4 in. in diameter. Not accepted: paint or hazardous material, Styrofoam, dirt or sod, commercial or landscaping materials",
    "Free for Denver residents",
    "City and County of Denver drop-off near S. Quebec St. and E. Cherry Creek South Dr.; enter going south on Cherry Creek South Dr. Denver residents only, with proof of residency; 2 visits per resident per day; common residential vehicles only (no commercial vehicles, box trucks or trailers).",D02))
add("Tulsa",
  F("The M.e.t. Central Tulsa Recycling Center","3825 S. 79th E. Ave, Tulsa, OK 74145",
    "Daily 9:30am–3:30pm (hours from Sept 21, 2026)",
    "https://www.metrecycle.com/central-tulsa",
    "#1 and #2 plastic bottles, plastic bags, glass bottles, newspaper, office paper, magazines, phone books, flattened cardboard, aluminum cans, motor oil (5 gallon limit), cooking oil (5 gallon limit), antifreeze (5 gallon limit), eyeglasses, batteries (household and auto), electronic waste (free: cameras, computer batteries, towers, copiers/scanners, fax machines, keyboards/mice, laptops, microwaves, phones, printers, power cords, small appliances, UPS systems, VCR/DVD players; monitors and TVs for a fee). Not accepted: air conditioners, large appliances, items over 50 lb, light bulbs, vape devices, refrigerators",
    "Monitors and televisions require a small fee paid online before drop-off; other listed electronics are free",
    "The Metropolitan Environmental Trust (The M.e.t.) recycling center, at its new location; operating agency Show, Inc. E-waste rules: https://www.metrecycle.com/electronic-waste. M.e.t. office (918) 584-0584",D02))
add("Virginia Beach",
  F("Resource Recovery Center (tires & e-cycling)","1989 Jake Sears Road, Virginia Beach, VA",
    "Tue–Sat 7am–4:30pm",
    "https://pw.virginiabeach.gov/trash-recycling/landfill-and-rrc/resource-recovery-center",
    "Tires (up to 4 automobile or light truck tires per visit, with or without rims); electronics (calculators, cameras, cell phones, computer monitors, computers, DVD players, scanners, tablets, e-readers, fax machines, laptops, MP3 players, radios, televisions, TTYs; no CRT-containing electronics); cooking grease and oil; metals and appliances; clean concrete, brick and stone; brush and branches (under 4 ft long and 6 in. diameter); oyster shells; porcelain toilets and sinks; wooden pallets",
    "Free for Virginia Beach residents",
    "City of Virginia Beach Resource Recovery Center at the Landfill; tell the gate attendant you are dropping off for the Resource Recovery Center. Proof of residency and vehicle-type and trailer restrictions apply. Household hazardous waste is handled separately at the same site. (757) 385-4650",D02))
add("Richmond",
  F("Henrico County E-Cycling & Paper Shredding Event (Western Government Center)","Henrico County Western Government Center, 4301 E. Parham Road, Henrico, VA 23228",
    "Event: Sat Dec 12, 2026, 10am–1pm",
    "https://cvwma.com/event/henrico-county-e-cycling-and-paper-shredding-event/",
    "Electronics: TVs, monitors, computer equipment, holiday light strands, smartphones, tablets, small appliances and other electronic devices; personal papers for shredding (in paper bags or cardboard boxes). Not accepted: loose batteries, lightbulbs, thermostats, mercury-containing devices, smoke detectors, anything containing chemicals, liquids, powders, oils or Freon",
    "Some fees apply",
    "Henrico County electronics recycling and paper shredding event for county residents, organized by the Henrico County Police Department and Henrico County Public Utilities and listed on the CVWMA events calendar.",D02))
# Re-verified against the official page on 2026-12-02 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA/Securis Dec 5, DC Dec 12 on DPW's Eventbrite list, Chesterfield Mar 13 and Oct 30, 2027). No listed event has passed yet.
REVERIFIED02={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED02: f["checked"]=D02

# --- Dec 3 2026 daily pass additions (each verified against cited official source on 2026-12-03) ---
D03="2026-12-03"
add("San Francisco",
  F("Recology SF Transfer Station public area (tires & e-waste)","501 Tunnel Ave (enter on Recycle Road), San Francisco, CA 94134",
    "Mon–Fri 7am–4:30pm; Sat–Sun 7:30am–4pm; closed Christmas Day and New Year's Day",
    "https://www.recology.com/recology-san-francisco/sf-transfer-station/",
    "Tires (passenger/light truck and truck, with or without rims; loads of 10 or more only from a registered tire hauler with certification and a manifest); electronics (TVs of all sizes including CRT, plasma and LCD; computer monitors; laptops and other LCD devices; small electronic devices and corded appliances); batteries; fluorescent tubes and CFLs; washers, dryers, stoves, dishwashers and refrigerators; mattresses and box springs; general refuse, construction and demolition debris, green waste and inerts. No hazardous waste at the public drop-off area (household hazardous waste goes to the separate HHW facility on the same site)",
    "$60 minimum disposal fee per load; general refuse $274.57/ton. Tires: passenger or light truck $19.36 each without rim or $23.10 with rim, truck $37.46 without rim or $47.46 with rim, each as a surcharge plus weight. TVs, computer monitors, laptops and small electronics: no charge (separate loads of non-commercial, California-origin devices). Batteries: first 5 gallons per month free, then $3.93/lb. Fluorescent tubes/CFLs: first 30 per month free, then $4.49 each. $20 extra for loads not properly covered. Visa, MasterCard and cash; no checks",
    "Recology San Francisco's transfer station public disposal and recycling area. SF Environment lists it as open to all city residents and businesses, and as the place to take tires (https://www.sfenvironment.org/sfrecycles/item/tires). Recology's FAQ: up to 30 electronic items per month free when delivered without other material, $1.50 per piece beyond that. 415-330-1400",D03))
add("Fresno",
  F("Cedar Avenue Recycling & Transfer Station (CARTS) – tires & e-waste","3457 S Cedar Ave, Fresno, CA 93725",
    "Mon–Fri 7am–5pm; Sat 7am–2:30pm; closed Sunday",
    "https://www.cagliaenvironmental.com/disposal-costs",
    "Solid waste (garbage), green/yard waste, commingled recyclables, clean metal, wood/brush, electronic waste, appliances (with or without refrigerants), construction and demolition debris, mattresses and box springs (max 10 per day), bulky items and furniture, tires (auto with or without rim, truck, tractor; bulk loads of 10 or more). No household hazardous waste",
    "Every load: $16 environmental fee plus $10 fuel surcharge. Solid waste and green waste $92 (1-ton minimum charge rate); electronic waste $25 each or $400/ton; appliances with refrigerants $45, other appliances $20; auto tire $25 without rim or $30 with rim, truck tire $40, tractor tire $55, bulk tire load (10 or more) $410/ton; mattresses free (max 10/day); clean metal free",
    "Run by Caglia Environmental and listed by Fresno County Public Works and Planning for tires and e-waste (https://cleanupfresnocounty.com/special-handling/). More than 9 tires requires a tire manifest. Household hazardous waste goes to the Fresno County Environmental Compliance Center. (559) 233-1158",D03),
  F("American Avenue Disposal Site (tires)","18950 W American Ave, Kerman, CA 93630",
    "Mon–Fri 7am–3pm; Sat 8am–2:30pm",
    "https://cleanupfresnocounty.com/special-handling/",
    "Used tires; large appliances (without freon), stoves, washers/dryers, water heaters, mattresses and metal; solid waste and yard waste",
    "Tire rates start at $2.45 per passenger vehicle tire (Fresno County rate sheet)",
    "Fresno County's landfill (Fresno County Department of Public Works and Planning). Hours from the County's permitted-facilities list (https://cleanupfresnocounty.com/permitted-facilities/). Hauling more than nine tires needs an exemption letter from the Fresno County Department of Health. (559) 600-4259",D03),
  F("City of Clovis HHW Drop-Off Center","79 N. Sunnyside, Clovis, CA 93611",
    "Tue–Sat 9am–1pm",
    "https://cleanupfresnocounty.com/drop-off-locations/",
    "Antifreeze (up to 5 gallons), used motor oil (up to 5 gallons), household and automotive batteries (up to 5 gallons), household paint (up to 20 gallons per visit), fluorescent light bulbs/tubes (up to 4 per visit). Not accepted: spray paint, aerosol products, household, yard or pool chemicals",
    "Free",
    "City of Clovis household hazardous waste drop-off, listed by Fresno County Public Works and Planning. Residential waste only; no commercial or business waste. Stay in your vehicle; staff unload. 559-324-2604",D03))
add("Chicago",
  F("Naperville Household Hazardous Waste Facility","156 Fort Hill Drive, Naperville, IL 60540",
    "Sat & Sun 9am–2pm; no appointment (closed Easter Sunday, Independence Day and the day after Christmas in 2026)",
    "https://www.naperville.il.us/379/Household-Hazardous-Waste-Facility",
    "Aerosol cans (with product inside), asbestos (triple-bagged, up to 50 lb), automotive fluids (oil, gasoline, antifreeze), batteries (automotive, marine, sump pump, lithium, household/alkaline), e-cigarettes and vapes, fire extinguishers, flammables, fluorescent bulbs and CFLs (sealed, unbroken), household cleaners, drain openers and pool chemicals, mercury, oil-based paints and stains, peanut oil, poisons, pesticides and fertilizers, propane tanks up to 20 lb, solvents and strippers, thermostats, unknown hazardous substances. Not accepted: latex paint, tires, ammunition, explosives, compressed gas other than propane, helium tanks, medications, sharps, smoke detectors, radioactive materials, empty containers, trash",
    "Free (no charge to Illinois residents)",
    "City of Naperville facility, one of the Illinois EPA long-term household hazardous waste collection locations (https://epa.illinois.gov/topics/waste-management/waste-disposal/household-hazardous-waste/collections.html). Open to all Illinois residents; business waste not accepted. Each visit is limited to what fits in two facility rolling carts. 630-420-6095",D03))
add("Detroit",
  F("SOCRRA Recycling Drop-off Center (HHW & electronics)","995 Coolidge, Troy, MI 48084",
    "By appointment only; no access after 3pm; closed New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving and Christmas Day",
    "https://www.socrra.org/household-hazardous-waste-2",
    "Household hazardous waste: motor oil and oil filters, automotive batteries, brake/transmission fluids, gasoline (in a fire-marshal-approved container), pesticides, insecticides, herbicides, fungicides, fertilizer, old medication, household cleaners, ammonia, bleach, wood/metal cleaners and polishes, oil paints (not latex), adhesives and glues, paint thinner/remover, caulk, furniture strippers, rechargeable batteries, CFLs, 4 ft and 8 ft fluorescent tubes, LED lights, cooking oil, sharps in sealed rigid containers. Also electronics recycling, paper shredding and Styrofoam recycling. Not accepted: unlabeled or unknown waste, radioactive materials, explosives, spill clean-up waste, business or industrial hazardous waste",
    "",
    "Southeastern Oakland County Resource Recovery Authority (SOCRRA). Only for residents of SOCRRA's 12 member communities plus Bingham Farms, the City of Bloomfield Hills and Franklin Village; Rochester and Rochester Hills residents need a printed voucher bought from their city. ID must be shown; residency verified by the attendant. Schedule at (248) 288-5150 or online. Locations and hours (ZIP 48084 from this page): https://www.socrra.org/locations-hours-and-rates",D03))
# Henrico County e-cycling event page was rewritten on CVWMA (re-read 2026-12-03): host is now the Henrico County Solid Waste
# Division; accepted items, TV fees, paper limits and the not-accepted list changed. Same date, time and place.
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Henrico County E-Cycling & Paper Shredding Event (Western Government Center)":
            f["accepts"]="Electronics: computer systems and accessories, printers, copiers, scanners, fax machines, VCRs, camcorders, stereos, microwave ovens, holiday light strands and more; CRT, LCD, plasma and projection TVs (fee). Personal papers for shredding (in paper bags or cardboard boxes; limit 2 boxes or 3 paper grocery bags per vehicle; keep electronics out of paper bags). Not accepted: alkaline batteries, lightbulbs, air conditioning units, refrigerators, dehumidifiers, anything containing chemicals or material that would cause injury or illness"
            f["fees"]="TVs: $28–$40 each depending on type and size (credit/debit card accepted)"
            f["notes"]="Henrico County electronics recycling and paper shredding event for county residents, hosted by the Henrico County Solid Waste Division (event organizers listed: Henrico County Police Department and Henrico County Public Utilities) and listed on the CVWMA events calendar."
# Re-verified against the official page on 2026-12-03 (event dates unchanged: Baltimore Dec 4–5, Cleveland first Friday Dec 4,
# CVWMA/Securis Dec 5, DC Dec 12 (still the only upcoming date on DPW's Eventbrite list), Henrico Dec 12, Chesterfield Mar 13
# and Oct 30, 2027). No listed event has passed yet.
REVERIFIED03={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)",
  "Henrico County E-Cycling & Paper Shredding Event (Western Government Center)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED03: f["checked"]=D03

# --- Dec 4 2026 daily pass additions (each verified against cited official source on 2026-12-04) ---
D04="2026-12-04"
MTS_ACC=("Tires from passenger vehicles and motorcycles (limit 15 per customer per day; bicycle, ATV, other small and solid-core tires are charged as garbage; no tractor, heavy-equipment or semi tires); "
  "electronics as an Oregon E-Cycles location (desktop and laptop computers, printers, televisions, monitors, tablets, keyboards and mice; intact or broken; limit 7 items per person per day); "
  "motor oil and antifreeze (gallon-or-smaller unbreakable containers with screw-on lids; limit 20 gallons per customer per day); metal appliances; coolant appliances (limit 5 per day); recyclables; garbage, wood, yard debris and organics. "
  "Not accepted: vehicles, asbestos-containing material, burned materials or wildfire ash, flat/built-up roofing, loads of liquids, petroleum-contaminated soil, radioactive metals, electric-vehicle batteries")
MTS_FEE=("Tires: $30 for the first tire, then $2 each without rims or $4 each with rims (weighed and charged the garbage rate once the per-tire fee passes the garbage minimum). "
  "Free for residential customers: electronics, recyclables, metal appliances, motor oil and antifreeze. Garbage: $51 minimum (loads up to 240 lb) or $176.70/ton plus a $30 staffed-scale transaction fee; coolant appliances $30 each. "
  "Cash, cards, Apple/Google Pay and checks; 2% processing fee on credit cards")
MTS_NOTE=("Metro (greater Portland regional government) transfer station. Household hazardous waste goes to the co-located Metro hazardous waste facility, which has its own hours (listed separately). "
  "Fees effective July 1, 2026 per Metro's 2026 transfer-station flyer (https://www.oregonmetro.gov/sites/default/files/2026-06/metro-transfer-stations-what-to-know-2026.pdf). 503-234-3000")
add("Portland",
  F("Metro Central Transfer Station (tires & e-waste)","6161 NW 61st Ave, Portland, OR 97210",
    "General public: daily 8am–5pm; closed Fourth of July, Thanksgiving, Christmas and New Year's Day",
    "https://www.oregonmetro.gov/waste-disposal-and-prevention/need-get-rid-something/metro-central-transfer-station",
    MTS_ACC+"; mattresses and box springs (up to 4 per customer per day free)",MTS_FEE,MTS_NOTE,D04),
  F("Metro South Transfer Station (tires & e-waste)","2001 Washington St, Oregon City, OR 97045",
    "General public: daily 8am–5pm; closed Fourth of July, Thanksgiving, Christmas and New Year's Day",
    "https://www.oregonmetro.gov/waste-disposal-and-prevention/need-get-rid-something/metro-south-transfer-station",
    MTS_ACC,MTS_FEE,MTS_NOTE,D04))
add("Atlanta",
  F("Seminole Road Landfill (tires)","4203 Clevemont Road, Ellenwood, GA 30294",
    "Mon–Fri 8am–5pm; Sat 8am–4pm (the County's recycling-program page lists Sat 8am–3:30pm; call ahead)",
    "https://dekalbcountyga.gov/departments/public-works/solid-waste-management/bulky-items-and-special-collections",
    "Tires; self-haul waste with pay-per-weight pricing; construction materials; appliances containing Freon; electronics recycling drop-off (County recycling-program page)",
    "Tires: $3.50 each under 18 inches, $16 each over 18 inches, $30 each with rims. 2026 County fee schedule: minimum processing fee $14.70; appliances containing Freon $50.40 each; minimum scale fee $16.50 (0–250 lb), rising by weight to $99.80/ton over 1,999 lb",
    "DeKalb County Department of Solid Waste Management landfill; the County lists it as a self-haul option for residents. DeKalb's bulky-item collection does not take tires. "
    "Fee schedule: https://dekalbcountyga.gov/sites/default/files/2026-07/2026%20Landfill%2C%20Transfer%20Station%2C%20%26%20Animal%20Crematorium%20Fees%20-%20Final.pdf ; "
    "electronics drop-off: https://dekalbcountyga.gov/departments/public-works/solid-waste-management/recycling-program . 404-687-4040",D04),
  F("Cobb County Transfer Station (tires & electronics)","1897 County Services Parkway, Marietta, GA 30008",
    "Mon–Fri 7am–5pm; Sat 7am–4pm; closed Sunday and county holidays",
    "https://www.cobbcounty.gov/swb/waste-disposal",
    "Household solid waste and construction/demolition debris; tires; mattresses; propane tanks; paint; aluminum scrap; antifreeze; carpet padding; used motor oil; refrigerators and Freon-containing appliances; "
    "electronics for recycling (computers, CPUs, monitors, laptops, keyboards, printers, copiers, fax machines, scanners, phones, cell phones, cameras, stereos, VCRs, microwave ovens, rechargeable batteries, UPS battery back-ups and other listed devices). Televisions are not recycled and are charged regular tipping-floor fees",
    "Cobb County residents: $14 minimum for the first 400 lb of household waste or C&D debris, then $0.03/lb; out-of-county: $70 minimum / $70 per ton. Tires $15 each; mattresses $16 each; propane tanks $15 each; paint $8 per gallon can (however full); Freon $5. Electronics recycling fee: call (770) 485-8940",
    "Run by GFL Environmental for Cobb County. A valid Georgia driver's license is the only proof of residence accepted. Electronics list and TV rule from Keep Cobb Beautiful's recyclable-items page (https://www.cobbcounty.gov/keep-cobb-beautiful/recycling/recyclable-items); tell the scale operator you are bringing electronics. (770) 485-8940",D04))
add("Boston",
  F("Cambridge DPW Recycling Center (electronics & batteries)","147 Hampshire St, Cambridge, MA",
    "Tue 4–7:30pm; Thu 4–7:30pm; Sat 9am–4pm",
    "https://www.cambridgema.gov/services/recyclingcenter",
    "Electronics (small appliances, computers, cell phones, string lights and other small electronics); batteries (sort alkaline from other batteries); fluorescent bulbs; mercury items (thermometers, thermostats); plastic bags; books; scrap metal items (no sealed containers, no appliances); bulky plastics; printer cartridges; blue-cart recyclables. "
    "Not accepted: trash, propane tanks, fire extinguishers, chemical liquids (cleaners, glues, removers, car fluids, insecticides, pesticides), waste fuels (antifreeze, gasoline, kerosene, Sterno, motor oil), oil-based and latex paint",
    "",
    "City of Cambridge Department of Public Works, in the back right corner of the DPW yard. Open to Cambridge residents, and to Cambridge small businesses and non-profits with 50 or fewer employees; contact DPW before bringing more than 50 items. Neighborhood pop-up events resume in spring 2027. City Hall 617-349-4000",D04))
CBUS_ACC=("Electronics (desktop and notebook computers, printers, faxes, copiers, scanners, cell phones, tablets, keyboards, mice and computer accessories); recycling; food scraps; yard waste; good-condition clothing, shoes and furniture; bicycles; scrap metal and non-refrigerant appliances; used cooking oil; poor-condition furniture and mattresses; polystyrene. "
  "Not accepted: hazardous, flammable or explosive materials; tires, auto parts or motor oil; construction and demolition waste; refrigerated appliances; drums or cylinders; medical waste; commercial waste")
CBUS_HRS="Tue–Sat 9am–5pm; closed Sun–Mon, holidays that fall Tue–Sat, and Tuesdays after Monday holidays (closed Fri Dec 25, 2026)"
CBUS_SRC="https://www.columbus.gov/Services/Trash-Recycling-Bulk-Collection/How-to-Dispose-or-Recycle/Other-Recycling-Options/Waste-and-Reuse-Convenience-Centers"
CBUS_NOTE="City of Columbus drive-up, self-service center. Columbus residents only, for materials from their homes; not open to commercial businesses or landscape companies. Household hazardous waste goes to SWACO's facility at 645 E. 8th Ave. 311 or (614) 645-3111"
add("Columbus",
  F("Alum Creek Waste and Reuse Convenience Center","2100 Alum Creek Drive, Columbus, OH 43207",CBUS_HRS,CBUS_SRC,CBUS_ACC,"Free for Columbus residents",CBUS_NOTE,D04),
  F("Georgesville Waste and Reuse Convenience Center","1550 Georgesville Road, Columbus, OH 43228",CBUS_HRS,CBUS_SRC,CBUS_ACC,"Free for Columbus residents",CBUS_NOTE,D04))
# Re-verified against the official page on 2026-12-04 (event dates unchanged: Baltimore Dec 4–5 (Dec 4 is today),
# Cleveland first Friday Dec 4 (today), CVWMA/Securis Dec 5, DC Dec 12 (still the only upcoming date on DPW's Eventbrite
# list), Henrico Dec 12, Chesterfield Mar 13 and Oct 30, 2027). No listed event has passed yet.
REVERIFIED04={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)",
  "Henrico County E-Cycling & Paper Shredding Event (Western Government Center)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED04: f["checked"]=D04

# --- Dec 5 2026 daily pass additions (each verified against cited official source on 2026-12-05) ---
D05="2026-12-05"
PGH_SRC="https://www.pittsburghpa.gov/Resident-Services/Trash-Recycling/Drop-Off-Info-Additional-Resources/Recycling-Drop-Off-Locations"
PGH_ACC=("Tires (two tires per day per resident, rims removed); curbside recyclables; yard waste; Christmas trees; scrap metal (red roll-off dumpsters). "
  "Electronics, hazardous waste and batteries are not accepted at the City drop-off sites")
PGH_FEE=("Yard waste: free for cars and SUVs; $22 for trucks, vans and vehicles towing trailers; $54 for dump trucks and large box vans (DPW Director approval required). "
  "Checks and money orders payable to \"Treasurer, City of Pittsburgh\" only; no cash or card")
PGH_NOTE=("City of Pittsburgh Department of Public Works division yard. Glass goes to the Strip District or Construction Junction drop-offs. "
  "Electronics and household hazardous waste go to the City's Noble Environmental appointment program (listed separately).")
add("Pittsburgh",
  F("East End DPW 2nd Division Drop-Off (tires)","6814 Hamilton Ave, Pittsburgh, PA 15208","Mon–Sat 8am–1:30pm",PGH_SRC,PGH_ACC,PGH_FEE,PGH_NOTE+" 412-665-3610",D05),
  F("Hazelwood DPW 3rd Division Drop-Off (tires)","40 Melanchton St, Pittsburgh, PA 15207","Mon–Fri 8am–1:30pm",PGH_SRC,PGH_ACC,PGH_FEE,PGH_NOTE+" 412-422-6545",D05),
  F("West End DPW 5th Division Drop-Off (tires)","1330 Hassler St, Pittsburgh, PA 15220","Mon–Fri 8am–2pm; Sat 7am–3pm",PGH_SRC,PGH_ACC,PGH_FEE,PGH_NOTE+" 412-937-3054",D05))
MKE_SRC="https://city.milwaukee.gov/sanitation/DropOff"
MKE_HRS="Winter (Nov 29, 2026–Apr 4, 2027): Tue–Sat 7am–3pm. Summer (Apr 5–Nov 27, 2027): Tue–Sun 7am–3pm. Closed City holidays (observed and actual)"
MKE_ACC=("Tires (maximum 5 passenger tires); electronics (TVs maximum 3); motor oil and filters; antifreeze; car batteries; cooking oil; appliances; scrap metal; concrete; large cardboard and curbside recyclables; "
  "brush, grass, garden debris, leaves and logs; garbage, old furniture and mattresses; construction or remodeling debris")
MKE_FEE=("Tire fee currently waived (limit 5 per party). TVs $5 each (maximum 3); other listed electronics free. Load-size fees: under 1 cubic yard (passenger car) free; 1–3 yd³ $20; 3–6 yd³ $30; 6–10 yd³ $50; 10–18 yd³ $90. "
  "Normal recyclables and scrap metal free regardless of volume. Cash, debit and major credit cards")
MKE_NOTE=("City of Milwaukee Department of Public Works self-help drop-off center for City of Milwaukee residents and property owners; current state- or City-issued photo ID required "
  "(a property tax bill or recent utility bill in the same name if the ID shows an address outside the City). No staff help unloading. Box trucks or trailers over 16 ft, dump trucks, flatbeds and semis are refused. "
  "Household hazardous waste goes to MMSD's Home Hazmat sites. Electronics fee detail: https://city.milwaukee.gov/recycle/what/Recycling-Directory . 414-286-CITY (2489)")
add("Milwaukee",
  F("City of Milwaukee Industrial Road Drop Off Center (tires & e-waste)","6660 N Industrial Road, Milwaukee, WI",MKE_HRS,MKE_SRC,MKE_ACC,MKE_FEE,MKE_NOTE,D05),
  F("City of Milwaukee Lincoln Avenue Drop Off Center (tires & e-waste)","3879 W Lincoln Avenue, Milwaukee, WI 53215",MKE_HRS,MKE_SRC,MKE_ACC,MKE_FEE,
    MKE_NOTE+" MMSD's household hazardous waste drop-off at this address has its own hours (listed separately).",D05))
add("Richmond",
  F("Richmond Bring One for the Chipper (tree, shredding & e-cycling event)","1710 Robin Hood Road, Richmond, VA 23220",
    "Event: Sat Jan 9, 2027, 10am–2pm (drive-through)",
    "https://www.rva.gov/press-releases-and-announcements-public-works/news/bring-one-chipper-richmonds-annual-christmas",
    "Electronics: computer systems (hard drive or CPU) and accessories (cables, wires, keyboards, mice, speakers), VCRs, camcorders, stereos, all phones, televisions, computer monitors, printers and other electronic equipment (almost anything with a plug); "
    "paper documents for shredding (up to 5 paper bags or boxes; remove staples and clips); real Christmas trees (remove lights and decorations)",
    "Tree recycling and paper shredding free. Electronics: many items free; fees for some (CVWMA event listing): TVs $23–$37 by type and size; monitors $10 LCD, $21 CRT; hard drives $6; cell phones and tablets $6 (removable battery) or $10 (internal battery); printers $5.25 under 25 lb, $16 over 25 lb; floor-model copiers $40. Credit or debit accepted",
    "City of Richmond Department of Public Works and the Clean City Commission, 18th annual event, for Richmond residents only; no commercial or business items. Fee list also on CVWMA's event page: https://cvwma.com/event/richmonds-bring-one-for-the-chipper/ . AskPublicWorks@rva.gov",D05))
# Re-verified against the official pages on 2026-12-05: Baltimore Dec 4–5 (Dec 5 is today; city page lists no 2027 dates yet),
# Cleveland first-Friday HHW (Dec 4 session has passed; the City page gives no specific next date, and Jan 1 2027 is New Year's Day,
# so no next date is stated), CVWMA/Securis Dec 5 (today; Securis lists no 2027 schedule yet), DC Dec 12 (still the only upcoming
# date on DPW's Eventbrite collection), Henrico Dec 12, Chesterfield Mar 13 and Oct 30, 2027 (CVWMA calendar).
for m in M:
    for f in m["facilities"]:
        if f["name"] in ("Carr Center (Division of Waste)","Ridge Road Transfer Station"):
            f["hours"]=f["hours"].replace("(next: Fri Dec 4, 2026)","(the Dec 4, 2026 session has passed; the City page does not give the next date)")
REVERIFIED05={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Chesterfield County Shred, E-Cycle & HHW Recycling Event (Fairgrounds)",
  "Henrico County E-Cycling & Paper Shredding Event (Western Government Center)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED05: f["checked"]=D05

# --- Dec 6 2026 daily pass additions (each verified against cited official source on 2026-12-06) ---
D06="2026-12-06"
add("San Jose",
  F("SMaRT Station Recycling Center (tires & e-waste, Sunnyvale)","301 Carl Road, Sunnyvale, CA 94089",
    "Daily 8am–5pm; closed Thanksgiving, Christmas and New Year's Day",
    "https://www.sunnyvale.ca.gov/homes-streets-and-property/recycling-and-garbage/smart-station-recycling-center",
    "Self-haul garbage and materials, including tires, household discards, appliances, plumbing fixtures, furniture, green waste, construction and demolition debris, concrete, dirt, sod, clean wood, asphalt, brick and pavers. "
    "Residents of Sunnyvale and Mountain View only: electronics (computers, TVs and monitors, limit four), small appliances, microwave ovens, carbon monoxide alarms, household and auto batteries, fluorescent bulbs and tubes (limit 20), "
    "mercury thermostats, thermometers and CFLs, paint in original containers (Mon–Fri, PaintCare guidelines), used motor oil, oil filters and antifreeze (limit 10 gallons), cooking oil, sharps, holiday lights and textiles. "
    "Not accepted: hazardous waste, liquids, treated wood",
    "Garbage and self-haul materials (including tires): fees apply, set by material per cubic yard or per large item (City disposal rates). Listed recyclables accepted at no charge from eligible residents and businesses. $15 for uncovered loads",
    "City of Sunnyvale Materials Recovery and Transfer Station. Self-haul garbage is open to Cupertino, Los Altos, Los Altos Hills, Milpitas, Mountain View, Palo Alto, Santa Clara and Sunnyvale; free recycling and the residents-only items are for Mountain View and Sunnyvale. "
    "Bring a valid driver's license showing proof of residency (or a business license showing the operating location). Household hazardous waste goes to the County HHW program by appointment. 408-752-8530",D06),
  F("Palo Alto Household Hazardous Waste Station","2501 Embarcadero Way, Palo Alto, CA",
    "Every Saturday 9–11am; first Friday of each month 3–5pm. Holiday closures: Sat Dec 26, 2026; Fri Jan 1 and Sat Jan 2, 2027",
    "https://www.cityofpaloalto.org/Departments/Public-Works/Zero-Waste/What-Goes-Where/Household-Hazardous-Waste",
    "Paints (latex and oil-based), aerosols, thinners and solvents, propane/butane/MAPP and helium cylinders, lubricants; motor oil, oil filters, antifreeze, gasoline, automotive batteries, brake cleaners; fluorescent and LED bulbs; household and lithium batteries; "
    "small electronics with embedded batteries (cell phones, tablets, toothbrushes); mercury items; cleaners; cooking oil; medications (no controlled substances); sharps; pesticides, fertilizers, pool chemicals; fire extinguishers; nicotine vapes; asbestos (wetted, double-bagged, 2 bags max); road flares. "
    "Not accepted: electronics without embedded batteries (TVs, monitors, microwaves), cylinders over 5 gallons, radioactive or infectious waste, explosives, fireworks, ammunition, treated wood",
    "Fees not stated on the City page",
    "City of Palo Alto Zero Waste HHW Station, for Palo Alto residents only: show proof of residency (driver's license or vehicle registration). The County of Santa Clara asks Palo Alto residents not to book a County HHW appointment and to use this station. "
    "Limit 15 gallons or 125 lb per visit, in containers of 5 gallons or less; stay in your vehicle while staff unload the trunk. (650) 496-5910",D06))
add("Minneapolis",
  F("Ramsey County Environmental Center (HHW & electronics)","1700 Kent Street, Roseville, MN 55113",
    "Tue–Fri 11am–6pm; Sat 9am–4pm; closed Sun–Mon, County holidays and Christmas Eve",
    "https://www.ramseycountymn.gov/residents/recycling-waste/environmental-center",
    "Household hazardous waste: antifreeze, batteries (all types), bug and weed killers, cleaners, cooking oil, electrical cords and string lights, fluorescent and LED lights, gasoline, mercury products, empty needles and syringes, paint, propane tanks, used motor oil and filters, vaping devices. "
    "Electronics: cable boxes, cell phones and tablets, chargers and accessories, computers and laptops, gaming consoles, printers and scanners, speakers, TVs and monitors, VCRs; small appliances; scrap metal; household recycling; food scraps; plastic bags and film",
    "Free for residents of Ramsey, Anoka, Carver, Dakota, Hennepin, Scott and Washington counties",
    "Ramsey County's year-round drop-off; it replaced the County's Bay West and mobile HHW collection sites. HHW, electronics and small appliances use the Driveway #2 drive-through: stay in your vehicle and staff unload. "
    "Business waste: call 651-266-1199. A 24/7 used motor oil and filter shed is at 1352 Ben Franklin Road, Arden Hills. Recycling & Disposal Hotline 651-633-3279. Item lists: Ramsey County 2026 Recycling Guide, https://www.ramseyrecycles.com/wp-content/uploads/2026/03/2026-recycling-guide.pdf",D06))
add("Kansas City",
  F("Johnson County Household Hazardous Waste Facility (Overland Park)","11231 Mastin St., Overland Park, KS 66210",
    "By appointment only: Mon, Wed & Thu 8am–3pm (closed noon–1pm); also the second Saturday of each month, March–October, 8–11:30am",
    "https://www.jocogov.org/department/environment/hazardous-materials/schedule-drop",
    "Adhesives, aerosols, arts and crafts materials, automotive fluids, batteries (alkaline, lead-acid, lithium-ion, rechargeable), cleaning products, cooking oil, fluorescent bulbs and tubes, gasoline, ink cartridges, lawn and garden chemicals, motor oil (limit 5 gallons per month), "
    "1–3 lb oxygen, helium, CO2 and propane cylinders, paint (latex and oil-based), photo chemicals, pool chemicals, solvents, wood preservatives. Not accepted: electronics, tires, fire extinguishers, most compressed gas cylinders",
    "No charge for Johnson County residents. Re-blended latex paint for sale, $20–35 per 5-gallon bucket. Businesses, churches and schools apply separately and pay disposal fees",
    "Johnson County Department of Health and Environment facility for Johnson County residents only; stay in your car while staff unload. Gate opens at 8am; press the call button for your appointment. Free Store (10 items per person). "
    "The City of Olathe HHW facility also accepts materials from any Johnson County resident. Accepted items: https://www.jocogov.org/department/environment/hazardous-materials/accepted-items . 913-715-6907",D06),
  F("City of Olathe Household Hazardous Waste Facility","1420 S Robinson Dr., Olathe, KS 66061",
    "By appointment only: Wed–Fri 10am–6pm; Sat 8am–2pm. Monthly no-appointment HHW drop-off event (next: Sat Dec 12, 2026, 8am–2pm; electronic waste not accepted at the event)",
    "https://www.olatheks.gov/government/utilities/trash-recycling-yard-waste/household-hazardous-waste",
    "Aerosol cans, antifreeze and motor oil, household cleaners, cooking oil, diesel, gasoline and kerosene, fertilizers, fluorescent bulbs (non-PCB), latex and oil-based paints (up to 25 gallons), stains and varnish, thinners and solvents, pesticides, batteries (car, lithium, nickel-cadmium), propane tanks; "
    "electronic waste at appointments only, for Olathe residents only (photo ID required). Not accepted: tires, ammunition, explosives, smoke detectors, fire extinguishers, medical waste, Freon items, oxygen tanks",
    "No charge for Johnson County residents",
    "City of Olathe year-round HHW program for Johnson County residents only; business waste is not accepted. Liquids must be in containers of 5 gallons or less and labeled if not in the original container; containers are not returned. "
    "Product Re-Use Store next door at 1436 S Robinson Dr. (Mon–Fri 10am–3pm). 913-971-9311",D06))
# Re-verified against the official pages on 2026-12-06: Baltimore Sisson Street Dec 4–5 has been held (the City page lists no 2027 dates),
# CVWMA/Securis Dec 5 has been held (Securis's published schedule is 2026 only; no 2027 dates yet, so no next date is given),
# Cleveland first-Friday HHW (City page still gives no specific next date), DC Dec 12 (DPW special waste page), Henrico Dec 12 and
# Bring One for the Chipper Jan 9 2027 (CVWMA Henrico page upcoming events), Chesterfield Mar 13 / Oct 30 2027 (unchanged).
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Sisson Street Residential Recycling Center (HHW days)":
            f["hours"]="Collection days: Dec 4–5, 2026, 9am–5pm (held; this was the last 2026 session, and the City page lists no 2027 dates yet)"
        if f["name"]=="Securis First Saturday Electronics Recycling (CVWMA)":
            f["hours"]="First Saturday of each month, 10am–2pm (the Dec 5, 2026 event has been held; Securis's published schedule covers 2026 only and lists no 2027 dates yet)"
REVERIFIED06={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Henrico County E-Cycling & Paper Shredding Event (Western Government Center)",
  "Richmond Bring One for the Chipper (tree, shredding & e-cycling event)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED06: f["checked"]=D06

# --- Dec 7 2026 daily pass additions (each verified against cited official source on 2026-12-07) ---
D07="2026-12-07"
add("Phoenix",
  F("Mesa Household Hazardous Materials Facility (tires & e-waste)","2412 N. Center St., Bldg. 2, Mesa, AZ 85201",
    "Wed–Sat 7am–2pm; closed Sun–Tue and City holidays (2026–27 closures still ahead: Christmas Eve, Christmas Day, New Year's Day 2027)",
    "https://www.mesaaz.gov/Utilities/Trash-Recycling/Resident-Programs/Household-Hazardous-Materials",
    "Appliances (limit 3 per day) and electronics: computers, monitors, flat-screen and tube TVs, printers, tablets, cell phones, stereos, DVD/VCR players, microwaves. "
    "Automotive products: car tires (no rims, limit 5 per day), motor oil, antifreeze, brake, power-steering and transmission fluid, gasoline, diesel, fuel additives, car batteries. "
    "Batteries (alkaline, automotive, marine, lithium-ion, rechargeable, cell phone and laptop); compressed gas and aerosols (propane, butane, helium, CO2); household cleaners; light bulbs; "
    "paint and craft supplies (latex and oil-based paint, stains, varnish, thinners, solvents, adhesives); pool and garden chemicals (fertilizer, weed killer, pest poison); cooking oil; fire extinguishers; fireworks; road flares; small arms ammunition; smoke detectors; thermometers and thermostats. "
    "Not accepted: commercial or industrial waste, construction waste (asbestos, carpet, railroad ties, treated wood), explosives and large ammunition, furniture and mattresses, medication, sharps and medical waste",
    "No additional cost for Mesa residents (funded by the Green & Clean utility fee)",
    "City of Mesa HHM facility for Mesa residents who pay the Green & Clean fee; Maricopa County island residents are not eligible. Bring proof of Mesa residency (driver's license with a Mesa address, or a Mesa utility bill or rent receipt with matching photo ID). "
    "No business or commercial waste. Drive-through: stay in your vehicle while staff unload; one visit per household per day. Automotive fluids limit 10 gallons per day in containers of 5 gallons or less; paint 20 gallons per day combined. Free Swap Shop inside (10 items per household). 480-644-4463 (voicemail), hhm.info@mesaaz.gov",D07))
add("Chicago",
  F("SWALCO Gurnee Household Chemical Waste Drop-Off","1311 N. Estes Street, Gurnee, IL 60031",
    "Year-round drop-off twice a month except December, by appointment only (recent sessions Saturdays 7am–2pm; no December 2026 sessions, and SWALCO's calendar lists no 2027 dates yet)",
    "https://www.swalco.org/165/Household-Chemical-Waste-HCW",
    "Automotive fluids (gas, antifreeze, used oil, brake fluid), acids, aerosols, asbestos-containing products, batteries (alkaline, rechargeable, damaged or defective, and non-automotive sealed lead-acid), cooking oils and fats, drain and household cleaners, metal polishes, "
    "driveway and deck sealers, paint removers, fertilizer, herbicide, pesticide, insecticide, fluorescent lamps (CFL and tubes), architectural paints (latex, acrylic, water-based, alkyd, oil-based, enamel), mercury items, metal coatings, nail polish and remover, oil-based stains and varnishes, pool chemicals, solvents. "
    "Not accepted: agricultural chemicals, pharmaceuticals, automotive and marine lead-acid batteries, bulky asbestos items, business waste, explosives and ammunition, fire extinguishers, fireworks, household electronics, lab chemicals, medical waste and sharps, propane tanks, smoke and CO detectors, tires",
    "Free for all Illinois residents",
    "Solid Waste Agency of Lake County (SWALCO) Household Chemical Waste program, residential waste only; no business, commercial or institutional waste. Containers larger than a standard 5-gallon bucket are not collected; no more than 20 gallons of any one waste type. "
    "Book an appointment through SWALCO; mobile collection events run April–October around Lake County. Item list: https://www.swalco.org/167/HCW-Accepted-Unacceptable-Items . 847-377-4950",D07))
add("Oklahoma City",
  F("City of Norman Household Hazardous Waste Facility","3803 Chautauqua Ave, Norman, OK 73072",
    "By appointment only: Wed–Sat 9am–3pm",
    "https://www.normanok.gov/HHWF",
    "Adhesives, aerosols, small arms ammunition, automotive products (brake, power-steering and transmission fluid, radiator flushes, refrigerants, fuel additives, degreasers), batteries (alkaline, lithium, Ni-Cd, Ni-MH, lead acid; no swollen or damaged lithium batteries), corrosives (acids, bleach, ammonia, drain cleaners), fireworks, "
    "flammable products and solvents, fuels (gasoline, diesel, kerosene, butane, lamp oil), helium tanks, home fire extinguishers, home-generated sharps, household cleaners, light bulbs (fluorescent, CFL, incandescent, LED), lighters and matches, latex and oil-based paints, stains and varnishes, mercury items, oxidizers, pet products (no medicated products), "
    "photo chemicals, pesticides, herbicides, fertilizers and other lawn and garden chemicals, pool and spa chemicals, small propane canisters (no BBQ grill tanks), flares, sealers, wood preservatives",
    "Fees not stated on the City page",
    "City of Norman Division of Environmental Resilience and Sustainability facility, open to Norman residents (City trash-service customers) by appointment with proof of residency. Request an appointment by voicemail at 405-366-5463 or by email to HouseholdHazardousWaste@NormanOK.gov with your name, address, phone and the types and number of items. "
    "Keep products in original labeled containers; do not mix. Motor oil, oil filters and antifreeze go to the City's separate self-serve station. Accepted items list: https://www.normanok.gov/sites/default/files/documents/2025-02/Accepted%20Items.pdf",D07))
add("San Diego",
  F("Escondido Household Hazardous Waste Disposal Site (HHW & e-waste)","1044 West Washington Avenue, Escondido, CA",
    "Two Saturdays per month, by appointment: 9am–12:30pm for City of Escondido residents; 12:45–2:45pm for unincorporated San Diego County residents",
    "https://escondido.gov/660/Household-Hazardous-Waste",
    "Household hazardous waste; electronic waste (computer monitors, televisions, CPUs, printers; limit five CRT units per customer, no limit on non-CRT items)",
    "E-waste free for City of Escondido residents; other fees not stated on the City page",
    "Operated by Escondido Disposal at the Escondido Disposal Transfer Station, for City of Escondido residents (appointments 760-745-3203) and unincorporated County residents (appointments 877-713-2784 or online via the County: https://www.sandiegocounty.gov/content/sdc/dpw/recycling/hhw/chd_hhwfacilities.html). "
    "Residential household hazardous waste only; business waste is not accepted. Bring proof of residency. Limit 15 gallons or 125 lb per trip (excluding e-waste), containers no larger than 5 gallons and clearly labeled. E-waste details: https://www.escondido.gov/655/Electronic-Waste-Disposal . Recycling Hotline 760-839-6216",D07))
# Re-verified against the official pages on 2026-12-07: DC Dec 12 (DPW Eventbrite collection, only upcoming event), Henrico Dec 12 and
# Bring One for the Chipper Jan 9 2027 (CVWMA Henrico page + CVWMA event page), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (published schedule still 2026 only; held text unchanged), Baltimore Sisson (City page still lists Aug–Dec 2026 only; held text unchanged).
REVERIFIED07={"Sisson Street Residential Recycling Center (HHW days)","DPW Special Waste Collection Event – RFK Stadium Lot 8",
  "Carr Center (Division of Waste)","Ridge Road Transfer Station","Securis First Saturday Electronics Recycling (CVWMA)",
  "Henrico County E-Cycling & Paper Shredding Event (Western Government Center)",
  "Richmond Bring One for the Chipper (tree, shredding & e-cycling event)"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED07: f["checked"]=D07

# --- Dec 8 2026 daily pass additions (each verified against cited official source on 2026-12-08) ---
D08="2026-12-08"
SJC="https://www.sjcfl.us/garbage-collection/"
sjacc=("Household hazardous waste: motor oil, oil filters, gasoline, wax, cleaners, soap, pool chemicals, pesticides, insecticides, grout, aerosol cans, antifreeze, adhesives, flea dip, car and appliance batteries, polishes, lubricants, muriatic acid, propane gas cylinders, solvents, thinner, transmission fluid, brake fluid, lighter fluid, fire extinguishers, linseed oil, naval jelly, photo chemicals. "
  "Obsolete electronics: monitors, televisions, CPUs, laptops, printers, scanners, copiers, fax machines, keyboards, mice, cables, game hardware, UPS units, external drives, modems, phones, radios, stereos, VCRs, speakers, small kitchen appliances, power tools. "
  "Also tires, latex and oil-based paint, and fluorescent bulbs (for a fee), household garbage, white goods and cardboard")
sjfee="Fee items (cash or check only): tires $2.75 each for 10 or less, $250 per ton for more than 10; latex paint $4 per gallon; oil-based paint $6 per gallon; fluorescent bulbs $1 (2–4 ft) or $2 (6–8 ft) each; commercial waste $69.57 per ton"
sjnote=("St. Johns County Solid Waste Division transfer station, open to residents and businesses. Residents bring proof of residence (driver's license with a current St. Johns County address). "
  "Fuel must be in an approved container, which may need to be left at the drop-off center. Solid Waste Division 904-827-6980, solidwaste@sjcfl.us")
sjhrs="Mon–Fri 7am–6pm; Sat 7am–1pm; closed Thanksgiving, Christmas and New Year's Day"
add("Jacksonville",
  F("St. Johns County Tillman Ridge Transfer Station (HHW, electronics & tires)","3005 Allen Nease Rd, Elkton, FL 32033",sjhrs,SJC,sjacc,sjfee,sjnote,D08),
  F("St. Johns County Stratton Road Transfer Station (HHW, electronics & tires)","250 North Stratton Rd, St. Augustine, FL 32095",sjhrs,SJC,sjacc,sjfee,sjnote,D08),
  F("Clay County Rosemary Hill Solid Waste Facility (HHW, electronics & tires)","3545 Rosemary Hill Road, Green Cove Springs, FL 32043",
    "Mon–Sat 7:30am–5:30pm",
    "https://www.claycountygov.com/community/garbage-and-recycling/household-hazardous-waste",
    "Household hazardous waste: automobile oil, oil filters, antifreeze, car and boat batteries, drain cleaners, fluorescent light tubes, liquid paint and paint thinners, pesticides, pool chemicals, polishes and strippers, propane tanks, and products labeled corrosive, flammable, reactive or toxic. "
    "Electronics: computer monitors and terminals, printers, scanners, fax machines, keyboards, mice, gaming hardware, external drives, modems, cables, cell phones and telephones, stereos, VCRs, digital cameras, radios, tape players. "
    "Passenger tires (22 inches or smaller)",
    "Electronics free; up to four passenger tires per month free for residents. Additional tires and business tires: passenger $240 per ton or $2.10 per 20 lb; large and OTR tires $380 per ton or $3.80 per 20 lb. Residents who pay the Solid Waste Assessment may bring 500 lb per month free",
    "Clay County Household Hazardous Waste Collection Center at the Rosemary Hill facility: Clay County residents only (ID required). Household materials only; business-generated hazardous waste and commercial electronic waste are not accepted. "
    "HHW limit 25 gallons per day. Electronics details: https://www.claycountygov.com/community/garbage-and-recycling/household-hazardous-waste/electronic-waste-recycling ; tire rules: https://www.claycountygov.com/community/garbage-and-recycling/frequently-asked-questions . (904) 284-6374",D08))
add("Austin",
  F("Round Rock Recycling Center HHW Drop-Off (Deepwood)","310 Deepwood Drive, Round Rock, TX 78681",
    "HHW drop-off Tue–Sat 12pm–4pm. Recycling Center (automotive products daily during regular hours) Mon–Sat 9:30am–6pm; closed Sundays and City holidays",
    "https://www.roundrocktexas.gov/city-departments/utilities-and-environmental-services/garbage-and-recycling/household-hazardous-waste-disposal/",
    "Up to 25 gallons per month combined of: adhesives, aerosol cans, automotive waste (oil, antifreeze, batteries), cleaning products, lawn and garden chemicals (fertilizers, herbicides, pesticides), mercury, paint, paint thinner and solvents, poisons, polishes, lacquer and varnishes, pool chemicals, smoke detectors, stain, turpentine. "
    "Recycling Center also takes antifreeze, brake/transmission/power-steering fluid, car batteries, gasoline (up to 5 gallons, approved container), motor oil (up to 5 gallons), oil filters, rechargeable batteries, fluorescent bulbs. "
    "Not accepted: more than 25 gallons per month, ammunition, commercial, business or industrial waste, containers larger than 5 gallons, electronics, explosives, fireworks and flares, gas cylinders, medical waste, radioactive materials, sharps, tires, trash, drums",
    "Free for City of Round Rock residents and HHW voucher holders; $60 per vehicle for non-residents (card or check only)",
    "City of Round Rock program. Bring a valid driver's license AND a recent City of Round Rock water bill or an HHW voucher (Fern Bluff MUD and Brushy Creek MUD residents can get vouchers). Keep products in original containers, seal and label them, do not bag or mix. Check in with the attendant. 512-218-5554, recycling@roundrocktexas.gov",D08))
# Re-verified against the official pages on 2026-12-08: DC Dec 12 (DPW Eventbrite collection, only upcoming event), Henrico Dec 12 and
# Bring One for the Chipper Jan 9 2027 (CVWMA Henrico page + CVWMA event page), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (published schedule still 2026 only; held text unchanged), Baltimore Sisson (City page still lists Aug–Dec 2026 only; held text unchanged).
REVERIFIED08=REVERIFIED07
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED08: f["checked"]=D08

# --- Dec 9 2026 daily pass additions (each verified against cited official source on 2026-12-09) ---
D09="2026-12-09"
add("Indianapolis",
  F("Hamilton County HHW Drop-Off Center (Noblesville)","1717 Pleasant Street, Noblesville, IN 46060",
    "Tue–Fri 8am–5pm; Sat 8am–1pm; closed Sun, Mon and County Government holidays (including election day and the Saturday before a traditional Monday holiday)",
    "https://www.hamiltoncounty.in.gov/262/Household-Hazardous-Waste",
    "Household hazardous waste: household cleaners, automotive wastes (used oil, antifreeze, fuels, car batteries), lawn and garden chemicals, fuels (5-gallon containers or smaller, 20 gallons per month), latex and oil-based paint, stains, varnishes, thinners, aerosols, adhesives, pool and photo chemicals, mercury thermostats and thermometers, grill-size and small propane cylinders, helium cylinders, cooking oil, fire extinguishers, fluorescent and LED lamps, smoke detectors, ink and toner, sharps in approved containers. "
    "Electronics: computers, monitors, printers, televisions, microwaves, DVD players, cords, vacuums, tablets, cell phones, holiday lights, small kitchen appliances. Freon appliances (refrigerators/freezers emptied, dehumidifiers, window AC). "
    "Car/truck tires (limit 5 per week, clean and free of water; no racing, agricultural or bicycle tires). Rechargeable batteries (lithium, NiCd, NiMH, lead acid; no alkaline)",
    "Televisions $20 each; the County pages list no other drop-off fees",
    "Hamilton County (Indiana) residents only, personal household waste only; no businesses, contractors, schools, municipalities, third-party drop-offs or commercial vehicles. Proof of residency required (valid driver's license, tax ID form or current utility bill with a form of ID). "
    "Advance registration encouraged but not required. Limit 200 pounds of chemical waste (including paint) per residence per month, containers 5 gallons or smaller; no leaking, unknown or bagged materials. "
    "Self-serve General Recycling Area on site, same hours. Materials list: https://www.hamiltoncounty.in.gov/270/Materials-Accepted-at-the-HHW-Drop-Off-C . 317-776-4005 (press 1), hhw.center@hamiltoncounty.in.gov",D09))
scacc=("Year-round recycling: aluminum, appliances (refrigerators, air conditioners and freezers intact; Freon removed on site), rechargeable and intact automotive batteries (no alkaline), cardboard and mixed paper, printer and toner cartridges, clothing and textiles, cooking oil, antifreeze (County residents, 3-gallon containers, 10 gallons per month), "
  "computers and electronics (CPUs, monitors, keyboards, laptops, printers, copiers, phones, TVs, DVD players, VCRs, stereos, game systems, cords, holiday lights), fluorescent bulbs. "
  "Seasonal household hazardous waste (May 1–Sep 30, County residents only): aerosols, poison, gas/fuel, herbicides, oil-based paint and stain, pesticides, pool chemicals, sealants, solvents, thermometers and thermostats. "
  "Not accepted: alkaline batteries, business/government waste, carpet, explosives and ammunition, latex or water-based paint, mattresses, medical waste, plastic bags and film, Styrofoam, smoke detectors, tires, VHS tapes, wet or dirty electronics")
scfee=("Per-unit electronics fees, e.g. CPU $5, CRT monitor $20, flat-screen monitor $5, flat-screen TV $15, CRT TV $30–$40, console/rear-projection TV $50, printer/copier $10; keyboards, laptops, phones, DVD players and game systems no charge. "
  "Appliances $15 (microwaves $5). Up to 5 fluorescent bulbs per month free for County residents. HHW $25 for up to 50 pounds, then $1 per pound")
scnote=("St. Charles County program. HHW is accepted from St. Charles County residents only, residential use only (no commercial or agricultural products), May 1 through September 30, Tuesday–Friday 9am–3pm, no appointment necessary. "
  "Keep materials in original or labeled containers, do not mix, and stay in your vehicle until assisted. The County may refuse items or change fees without notice. HHW questions 636-949-1800. HHW page: https://www.sccmo.org/918")
add("St. Louis",
  F("St. Charles County Recycle Works Central (e-waste & seasonal HHW)","60 Triad South Drive, St. Charles, MO 63304",
    "Mon–Sat 8:30am–4:30pm; closed County holidays. HHW May–September only, Tue–Fri 9am–3pm",
    "https://www.sccmo.org/892/Recycle-Works---Central",
    scacc.replace("cooking oil, antifreeze","cooking oil, motor oil and oil filters (2-gallon containers, 25 quarts per visit), transmission and hydraulic fluid (individuals only), scrap metal (County residents), antifreeze"),
    scfee,scnote+". 636-949-7900 ext. 4273",D09),
  F("St. Charles County Recycle Works West (e-waste & seasonal HHW)","2110 E. Pitman Ave., Wentzville, MO 63385",
    "Mon–Sat 8:30am–4:30pm; closed County holidays. HHW May–September only, Tue–Fri 9am–3pm",
    "https://www.sccmo.org/877/Recycle-Works-West",
    scacc,scfee,scnote+". 636-949-7900 ext. 4267",D09))
add("Omaha",
  F("River City Recycling & Transfer Station (Omaha bulky drop-off)","6404 South 60th Street, Omaha, NE (just north of Harrison Street)",
    "Easter to Thanksgiving: Mon–Fri 6am–4pm, Sat 6am–1pm. Thanksgiving to Easter: Mon–Fri 6am–4pm, Sat 7am–11:30am",
    "https://www.wasteline.org/special-waste-information/bulky-item-disposal/",
    "Bulky items: auto parts, bicycles and tricycles, boxes, concrete (very limited amounts), countertop appliances, drywall, empty cans/pails/buckets, furniture, lumber, mattresses, swing sets. Tree trunks, branches, brush and yard waste accepted but not subsidized. "
    "Not accepted: appliances, animal bedding, dead animals, hazardous waste (auto fluids, auto batteries, household and lawn chemicals, paint, turpentine; use Under The Sink), railroad ties",
    "City of Omaha cost-share: one-time $15 administrative fee per calendar year buys 4 dump vouchers (car load usually 1 voucher, pickup/van/trailer usually 2); loads over 1,500 lb may be charged the scale rate. Residents outside Omaha pay the full cost of disposal. Cashless. Hard hat $12, vest $6 if needed",
    "Private transfer station under contract with the City of Omaha. Omaha residents must ask for the \"city's cost share program\" before dumping and bring two proofs of residency (one each from: vehicle registration, state-issued ID, OPPD bill, MUD bill; names and street addresses must match). "
    "Maximum 4 subsidized loads per household per calendar year; loads must be tarped; safety vest and hard hat required outside the vehicle. Staff may refuse items and individuals, such as non-Omaha residents or commercial haulers. 402-889-8721",D09))
add("Atlanta",
  F("CHaRM DeKalb – Center for Hard to Recycle Materials","1225 Columbia Dr, Decatur, GA 30032",
    "Wed 9am–2pm; Sat 8am–2pm, by appointment only (2026 closure dates: Dec 24–28 and Dec 31)",
    "https://livethrive.org/charm/location/",
    "Household hazardous waste and other hard-to-recycle materials not accepted at the curb, plus sorted single-stream recycling. Live Thrive lists the items accepted at its two CHaRM locations on its website. Paper shredding only at scheduled shredding events (held at CHaRM DeKalb only)",
    "Recycling fees apply (operations are paid from grants, sponsorships, donations and recycling fees). Shredding events: $0.50 per pound for residents, $1 per pound for businesses, limit 3 banker's boxes per person",
    "Live Thrive nonprofit facility for residents and businesses. Appointments required. Next shredding event listed: Jan. 23 at CHaRM DeKalb. Live Thrive gives GPS coordinates 33°45'07.8\"N 84°16'05.0\"W for driving directions. 404-600-6386, questions@LiveThrive.org",D09))
# Source-confirmed updates to existing listings (2026-12-09):
# CHaRM Atlanta: Live Thrive location page "2026 CLOSURE DATES: DEC 24-28, DEC 31".
# New Orleans Recycling Drop-Off Center: nola.gov page now carries the heading "Recycling Drop-Off Closed For 2027"
# and links a Local Recycling Options PDF (Best Buy electronics, Liberty Tire tires; 311 large-item pickup for electronics and up to 4 tires).
for m in M:
    for f in m["facilities"]:
        if f["name"]=="CHaRM – Center for Hard to Recycle Materials":
            f["notes"]="Appointment only; 404-600-6386. Open to residents and businesses. Live Thrive's 2026 closure dates: Dec 24–28 and Dec 31"; f["checked"]=D09
        if f["name"]=="Recycling Drop-Off Center" and m["city"]=="New Orleans":
            f["hours"]="Saturdays 8am–1pm (the City page now says the Recycling Drop-Off is closed for 2027)"
            f["notes"]=("Orleans Parish residents only; businesses excluded. Household chemical HHW is annual Collection Day only (2026 was April 11). "
              "The City page (checked 2026-12-09) shows the heading \"Recycling Drop-Off Closed For 2027\" and links a Local Recycling Options list (https://nola.gov/nola/media/311/Files/Local-Recycling-Options.pdf): "
              "Best Buy for electronics, Liberty Tire for tires, Home Depot and Lowe's for batteries and light bulbs; eligible City-collected homes can request a 311 Large Item Pick Up for electronics and up to 4 waste tires per weekly collection")
            f["checked"]=D09
# Re-verified against the official pages on 2026-12-09: DC Dec 12 (DPW Eventbrite collection, only upcoming event), Henrico Dec 12 (CVWMA event page),
# Bring One for the Chipper Jan 9 2027 (CVWMA event page + rva.gov press release posted Dec 3 2026), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (published schedule still 2026 only; held text unchanged), Baltimore Sisson (City page still lists Aug–Dec 2026 only; held text unchanged),
# SWALCO (HCW page still says twice a month except December; calendar shows no HCW event text; listing unchanged).
REVERIFIED09=REVERIFIED07|{"SWALCO Gurnee Household Chemical Waste Drop-Off"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED09: f["checked"]=D09

# --- Dec 10 2026 daily pass additions (each verified against cited official source on 2026-12-10) ---
D10b="2026-12-10"
SPSAHHW="https://www.spsava.gov/161/Household-Hazardous-Waste-E-Waste"
spacc=("Household hazardous waste: automotive products (motor oil, fuel additives, carburetor and fuel injector cleaners, A/C refrigerants, starting fluids, automotive batteries, transmission and brake fluid, antifreeze, gasoline/diesel), "
  "batteries (rechargeable small sealed lead acid, NiCd, NiMH, lithium-ion; alkaline/zinc carbon), cleaning and home products (cooking oil, drain, toilet, tub/tile and oven cleaners, polishes, bleach, pool chemicals, degreasers, fire extinguishers), "
  "flammable products, indoor pesticides, lawn and garden products, mercury, painting and workshop supplies (all paint, stains and finishes, thinners and turpentine, strippers, adhesives, photographic chemicals, solvents). "
  "E-waste: computers, laptops, tablets, monitors and televisions, cell phones and telephones, small household appliances, A/C units, fans and heaters, stereo/video equipment, ink and toner, wires and cables; most electronics and anything with a cord")
spnote=("Southeastern Public Service Authority (SPSA) program for residents of the SPSA service area: a valid driver's license or proof of residence from the SPSA service area is required. "
  "No commercial HHW or regulated medical waste. Limits: 5 gallons of liquid or 75 pounds of solid HHW per day; 5 e-waste items per day. SPSA's HHW page says residents receive unlimited HHW or e-waste trips each year")
add("Virginia Beach",
  F("SPSA Chesapeake Transfer Station (HHW & e-waste days)","901 Hollowell Lane, Chesapeake, VA 23320",
    "HHW & e-waste: first Wednesday and third Saturday of each month, 9am–12pm. Residential trash: Mon 8am–5pm; Wed 8am–5pm (Chesapeake residents only); Sat 8am–12pm, and 12pm–4pm for Chesapeake residents only; Sun 12pm–4pm (Chesapeake residents only)",
    "https://www.spsava.gov/185/Chesapeake",spacc,
    "SPSA's pages list no HHW or e-waste fee. Household trash: free for SPSA-area residents up to 12 visits per calendar year; extra drop-offs $78 per ton, $20 minimum (City of Chesapeake)",
    spnote+". Used motor oil drop-off on site. 757-961-3943. HHW list: "+SPSAHHW,D10b),
  F("SPSA Norfolk Transfer Station (HHW & e-waste days)","3136 Woodland Avenue, Norfolk, VA 23504",
    "HHW & e-waste: every Tuesday and Saturday, 12pm–4pm. Norfolk residential trash: Sat 8am–4pm; Sun 12pm–4pm",
    "https://www.spsava.gov/190/Norfolk",spacc,
    "SPSA's pages list no HHW or e-waste fee",
    spnote+". Used motor oil drop-off on site. 757-961-3981. HHW list: "+SPSAHHW,D10b),
  F("SPSA Regional Landfill (HHW, e-waste & tires, Suffolk)","1 Bob Foeller Drive, Suffolk, VA 23434",
    "HHW & e-waste: Mon–Fri 8am–4pm; Sat 8am–12pm. Automobile tires: same hours",
    SPSAHHW,
    spacc+". Automobile tires (no more than 4 per day; SPSA Tire Processing Facility at the Regional Landfill). Scrap metal and appliances",
    "SPSA's pages list no HHW, e-waste or tire fee",
    spnote+". Commercial e-waste is accepted at the Regional Landfill. Tire limit from SPSA's Residential Waste Disposal Guidelines (https://www.spsava.gov/162). 757-961-3683",D10b))
add("Louisville",
  F("Floyd County Recycling Center (Grant Line Road, New Albany IN)","3005 Grant Line Road, New Albany, IN",
    "Tue–Thu 9am–5pm; Fri–Sat 9am–2pm (the price list header reads Tue–Fri 9am–5pm, Sat 9am–2pm). HHW: 2nd Saturday of each month, April–October only, 9am–1pm. Closed Dec 24–28, 2026 and Jan 1–4, 2027",
    "https://recyclefc.com/waste-prices/",
    "Recycling drop-off; electronic waste (anything with a screen, printers, computer towers, covered electronic devices, cell phones, cameras, DVD/cable boxes, peripherals, microwaves, TVs and CRT monitors); dry-cell batteries (accepted as e-waste year-round) and wet-cell car and small-engine batteries; "
    "fluorescent tubes year-round; tires (accepted during normal hours since May 26, 2026). Household hazardous waste (latex and oil-based paint, aerosols and household cleaners, spray paint, lamp oil, herbicides and pesticides, mercury) on HHW days only",
    "Paint $4 per gallon (1 gallon minimum); aerosols/household cleaners/spray paint/lamp oil $1 per item; herbicides/pesticides $5 per gallon (1 gallon minimum); fluorescent tubes $0.25 per linear foot; "
    "screens and laptops $20, TVs and CRT monitors $20, business printers $20, residential printers $10, computer towers $10, other covered devices $5, microwaves $5; dry-cell batteries $2 per pound; wet-cell batteries $5 each. Cash, check or card. Tire fee not listed",
    "Floyd County (Indiana) Solid Waste Management District drop-off center in the Louisville metro. The Galena Digital Library site (6954 Highway 150, Floyds Knobs) does not take e-waste or HHW. (812) 948-4733",D10b))
add("Cincinnati",
  F("Boone County Recycling Center (Burlington KY)","3275 Maplewood Drive, Burlington, KY 41005",
    "Residential drop-offs Fridays only, 8am–3:30pm (phones answered Mon–Fri 8am–3:30pm)",
    "https://www.boonecountyky.org/services/solid_waste/recycling_center.php",
    "Hard-to-dispose drop-off: auto batteries (lead acid), oil filters, scrap metal, appliances (with or without freon; remove all fluids except freon). Used oil and gasoline go to Boone County Fleet Services, 5645 Idlewild Road, Burlington",
    "The County page lists no drop-off fees",
    "Boone County (Kentucky) Fiscal Court recycling center in the Cincinnati metro. Ask about items not listed: 859-334-4808",D10b))
# Source-confirmed updates (2026-12-10): Virginia Beach HHW page re-read; it states HHW disposal is free and for Virginia Beach residents' primary residences (answers filled in facility_details).
# Indianapolis ToxDrop Perry Township: indy.gov (read 2026-12-10) says "The Perry Township Tox-Drop location will be closed December 26th."
for m in M:
    for f in m["facilities"]:
        if f["name"]=="ToxDrop – Perry Township Government Center":
            f["hours"]="2nd & 4th Sat 9am–2pm (closed Sat Dec 26, 2026 per indy.gov; sites closed 3rd and 5th Saturdays and major holidays)"; f["checked"]=D10b
REVERIFIED10=REVERIFIED09|{"Landfill & Resource Recovery Center HHW"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED10: f["checked"]=D10b

# --- Dec 11 2026 daily pass additions (each verified against cited official source on 2026-12-11) ---
D11="2026-12-11"
METEW="https://www.metrecycle.com/electronic-waste"
metew=("electronic waste (free: cameras, computer batteries, towers, copiers/scanners, fax machines, keyboards/mice, laptops, microwaves, phones, printers, power cords, small appliances, UPS systems, VCR/DVD players; monitors and TVs for a fee). "
  "Not accepted: air conditioners, large appliances, items over 50 lb, light bulbs, vape devices, refrigerators. M.e.t. centers do not accept hazardous waste or paint")
metfee="Monitors and televisions require a small fee paid online before drop-off; other listed electronics are free"
metnote=" E-waste rules: "+METEW+". M.e.t. centers do not accept hazardous waste or paint (https://www.metrecycle.com/hazardous-waste). M.e.t. office (918) 584-0584"
add("Tulsa",
  F("The M.e.t. Broken Arrow Recycling Center","302 N. Elm Pl., Broken Arrow, OK 74012",
    "Mon–Sat 8am–4pm; Sun 11am–4pm (hours from Sept 21, 2026)",
    "https://www.metrecycle.com/broken-arrow",
    "#1 and #2 plastic bottles, plastic bags, glass bottles, newspaper, office paper, magazines, phone books, flattened cardboard, paperboard (only this center), aluminum and steel cans, scrap metal (only this center), motor oil (5 gallon limit), cooking oil (5 gallon limit), antifreeze (5 gallon limit), eyeglasses, batteries (household and auto), "+metew,
    metfee,
    "The Metropolitan Environmental Trust (The M.e.t.) recycling center north of the railroad tracks on the west side of the road, just south of the car wash; operating agency Show, Inc."+metnote,D11),
  F("The M.e.t. Sand Springs Recycling Center","312 E. Morrow Rd., Sand Springs, OK 74063",
    "Daily 9am–3pm (hours from Sept 21, 2026)",
    "https://www.metrecycle.com/sand-springs",
    "#1 and #2 plastic bottles, plastic bags, glass bottles, newspaper, office paper, magazines, phone books, flattened cardboard, aluminum and steel cans, motor oil (5 gallon limit), cooking oil (5 gallon limit), eyeglasses, batteries (household and auto), "+metew,
    metfee,
    "The Metropolitan Environmental Trust (The M.e.t.) recycling center on the south side of Morrow Rd., just before the train tracks; operating agency Show, Inc."+metnote,D11),
  F("The M.e.t. Downtown Tulsa Recycling Center","1101 S. Cincinnati Ave., Tulsa, OK 74119",
    "Daily 9am–12pm (the M.e.t. page says drop-offs of acceptable material can be made at any time)",
    "https://www.metrecycle.com/downtown-tulsa",
    "#1 and #2 plastic bottles, plastic bags, glass bottles, newspaper, office paper, magazines, phone books, flattened cardboard, aluminum cans, motor oil (5 gallon limit), cooking oil (5 gallon limit), eyeglasses, batteries (household and auto), "+metew,
    metfee,
    "The Metropolitan Environmental Trust (The M.e.t.) recycling center on the east side of Cincinnati Ave., south of 11th Street; operating agency A New Leaf."+metnote,D11),
  F("The M.e.t. Claremore Recycling Center","810 W. Ramm Rd., Claremore, OK 74017",
    "Mon–Sat 10am–3pm; Sun 12pm–5pm",
    "https://www.metrecycle.com/claremore",
    "#1 and #2 plastic bottles, plastic bags, glass bottles, newspaper, office paper, magazines, phone books, flattened cardboard, aluminum and steel cans, motor oil (5 gallon limit), cooking oil (5 gallon limit), eyeglasses, batteries (household and auto), "+metew,
    metfee,
    "The Metropolitan Environmental Trust (The M.e.t.) recycling center in the Tulsa metro; operating agency Home of Hope."+metnote,D11))
add("Memphis",
  F("Farrisview Convenience Center","3207 Farrisview Blvd, Memphis, TN 38118",
    "Fri–Sun 9am–3pm, weather permitting",
    "https://memphistn.gov/convenience-center-locations-solid-waste/",
    "Clutter and debris from your house, yard and neighborhood (the City page does not list specific materials; call before bringing tires, electronics or chemicals)",
    "",
    "One of the City of Memphis's two Solid Waste Convenience Centers (the other is Collins Yard, 304 Collins St). City of Memphis Solid Waste, 901-636-6500 (Mon–Fri 8am–4:30pm)",D11))
# Source-confirmed update (2026-12-11): The M.e.t. Hazardous Waste page states "M.e.t. Centers DO NOT accept Hazardous Waste or Paint." (answers filled for Central Tulsa).
# Re-verified against the official pages on 2026-12-11: DC Dec 12 (DPW page + Eventbrite collection, only upcoming event), Henrico Dec 12 (CVWMA event page),
# Bring One for the Chipper Jan 9 2027 (CVWMA event page + rva.gov press release posted Dec 3 2026), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (published schedule still 2026 only; held text unchanged), Baltimore Sisson (City page still lists Aug–Dec 2026 only; held text unchanged),
# SWALCO (HCW page still says twice a month except December; listing unchanged). Also The M.e.t. Central Tulsa (answers filled from the M.e.t. Hazardous Waste page).
REVERIFIED11=REVERIFIED09|{"The M.e.t. Central Tulsa Recycling Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED11: f["checked"]=D11

# --- Dec 12 2026 daily pass additions (each verified against cited official source on 2026-12-12) ---
D12b="2026-12-12"
WTIRE="https://www.wake.gov/departments-government/solid-waste-management/facilities/scrap-tire-recycling"
wtacc="Whole, clean scrap tires removed from the rim, generated in Wake County. Not accepted: cut tires, tires with rims, construction equipment tracks, oversized farm or construction equipment tires, tires from tire dumps or cleanups, tires bought or sold outside North Carolina"
wtfee="Free for Wake County residents"
wtnote=("Wake County Solid Waste Management scrap tire facility for residents and businesses. Residents dropping off more than 5 tires must complete Part 1 of the NC Scrap Tire Certification Form; "
  "tire retailers, collectors, processors and haulers must bring a completed NC Scrap Tire Certification Form (and in some cases an E-500G form). Wake County Solid Waste 919-856-7400")
add("Raleigh",
  F("North Wake Scrap Tire Facility","9033 Deponie Drive, Raleigh, NC 27614","Mon–Sat 8am–4pm",WTIRE,wtacc,wtfee,
    wtnote+". The County page also lists this site as 9031 Deponie Drive in its residents section",D12b),
  F("South Wake Scrap Tire Facility","6160 Old Smithfield Road, Apex, NC 27539","Mon–Sat 8am–4pm",WTIRE,wtacc,wtfee,wtnote,D12b))
add("Salt Lake City",
  F("Salt Lake Valley Landfill (residential tire drop-off)","6030 W. California Ave. (1300 S.), Salt Lake City, UT 84104",
    "Mon–Sat 7am–5pm; closed Sundays, New Year's Day, Thanksgiving Day and Christmas Day",
    "https://www.saltlakecounty.gov/landfill/pricing/",
    "Tires from residential customers, placed in the designated tire recycling pile in the Citizens Unloading area. Not accepted: tires from waste tire transporters or commercial operations, tires larger than semi-truck tires, off-road equipment tires. The landfill also takes self-hauled municipal solid waste and has residential recycling bins",
    "$4 per tire, 12 tires max per load; other loads $17 flat rate (cars, SUVs, pickups, hand-unloaded trailers) or by the ton",
    "Salt Lake County landfill; tires are residential only (no businesses). All loads must be securely covered or an extra fee equal to the disposal price applies. Household hazardous waste, computers, TVs and paint go to the separate HHW facility at the same site. 385-468-6370. Hours: https://www.saltlakecounty.gov/landfill/",D12b))
SBPW="https://sbpg.net/171/Public-Works"
sbacc="Residential dump site (the Parish Public Works page does not list accepted materials; call before bringing tires, electronics or chemicals)"
sbnote="One of St. Bernard Parish's two public dump sites, listed on the Parish Department of Public Works page. Public Works 504-278-4300"
add("New Orleans",
  F("St. Bernard Parish Paris Road Dump Site","5120 Paris Rd., Chalmette, LA","Daily 7am–3:45pm",SBPW,sbacc,"",sbnote+" (the other is at the E.J. Gore Pump Station, 7701 E. Judge Perez Dr.)",D12b),
  F("St. Bernard Parish E.J. Gore Pump Station Dump Site","7701 E. Judge Perez Dr., St. Bernard Parish, LA","Daily 7am–3:45pm",SBPW,sbacc,"",sbnote+" (the other is at 5120 Paris Rd. in Chalmette)",D12b))
# Source-confirmed update (2026-12-12): El Paso Collection Stations page lists the Northeast station at 9171 Stahala Dr, El Paso, TX 79924 (was 4501 Hondo Pass Dr),
# and states residents only (no commercial businesses or contractors) and a 5-gallon monthly paint/motor-oil limit (answers filled for all five stations).
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Citizen Collection Station – Northeast": f["address"]="9171 Stahala Dr, El Paso, TX 79924"
# Re-verified against the official pages on 2026-12-12: DC Dec 12 (DPW page + Eventbrite collection shows it as "Today", only upcoming event; it is a past event from Dec 13),
# Henrico Dec 12 (CVWMA event page, today), Bring One for the Chipper Jan 9 2027 (CVWMA event page + rva.gov press release), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (published schedule still 2026 only; held text unchanged), Baltimore Sisson (City page still lists Aug–Dec 2026 only; held text unchanged),
# SWALCO (HCW page still says twice a month except December; listing unchanged). Also the five El Paso Citizen Collection Stations (answers filled from the City page).
REVERIFIED12D=REVERIFIED09|{f"Citizen Collection Station – {n}" for n in ["Northeast","Central","Westside","Mission Valley","Eastside"]}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED12D: f["checked"]=D12b

# --- Dec 13 2026 daily pass additions (each verified against cited official source on 2026-12-13) ---
D13="2026-12-13"
SWF="https://www.stopwaste.org/recycling-disposal/hazardous-waste/household-hazardous-waste/drop-off-facilities"
swacc=("Household hazardous waste: batteries (household, rechargeable, lithium up to 5 lbs, automotive lead-acid), latex and oil-based paint, stains, varnishes and thinners, "
  "electronics (computers, monitors, TVs, phones, microwaves), motor oil, antifreeze, brake fluid and gasoline, pesticides, herbicides, fertilizers and pool chemicals, household cleaners, "
  "fluorescent lighting, propane tanks 5 gallons or smaller, sharps in puncture-proof containers, aerosol cans. Not accepted: medications, large appliances, construction materials, explosives, "
  "radioactive materials, large compressed gas cylinders, business waste, large e-bike/vehicle lithium batteries")
swfee="Free for Alameda County residents (no appointment needed)"
swnote=("One of four Alameda County HHW drop-off facilities run through StopWaste. Alameda County residents only, not businesses; bring a driver's license or state ID, recent utility bill or rental/ownership agreement "
  "showing your Alameda County address. Limit 125 pounds or 15 gallons per visit, 5 gallons or 50 pounds per container; waste must be brought by the household resident. Stay in your vehicle; staff unload. "
  "Alameda County HHW Program (800) 606-6606. Item list: https://www.stopwaste.org/recycling-disposal/hazardous-waste/household-hazardous-waste")
add("San Francisco",
  F("Oakland Household Hazardous Waste Facility (Alameda County)","2100 East 7th Street, Oakland, CA",
    "Wed–Fri 9am–2:30pm; Sat 9am–4pm; closed Sun–Tue; holiday closures listed: July 4, Nov 23–28, Dec 21–26",SWF,swacc,swfee,
    swnote+". Marine flares, fireworks and ammunition are accepted here (Oakland, Livermore and Hayward only)",D13),
  F("Hayward Household Hazardous Waste Facility (Alameda County)","2091 West Winton Ave., Hayward, CA",
    "Thu–Fri 9am–2:30pm; Sat 9am–4pm; closed Sun–Wed; holiday closures listed: July 4, Nov 23–28, Dec 21–26",SWF,swacc,swfee,
    swnote+". Marine flares, fireworks and ammunition are accepted here (Oakland, Livermore and Hayward only)",D13),
  F("Livermore Household Hazardous Waste Facility (Alameda County)","5584 La Ribera St., Livermore, CA",
    "Thu–Fri 9am–2:30pm; Sat 9am–4pm; closed Sun–Wed; holiday closures listed: July 4, Nov 23–28, Dec 21–26",SWF,swacc,swfee,
    swnote+". Marine flares, fireworks and ammunition are accepted here (Oakland, Livermore and Hayward only)",D13),
  F("Fremont Household Hazardous Waste Facility (Alameda County)","41149 Boyce Road, Fremont, CA",
    "Wed–Fri 8:30am–2:30pm; Sat 8:30am–4:30pm; closed Sun–Tue; holiday closures listed: July 4, Nov 26, Dec 25",SWF,swacc,swfee,
    swnote+". Part of the Fremont Recycling and Transfer Station",D13))
DDPW="https://detroitmi.gov/departments/department-public-works/refuse-collection/bulk-yard-waste/free-citizen-bulk-drop-centers"
dacc=("Bulk household items and yard waste (up to 1,000 lbs or 1 cubic yard per person per day) and up to 4 tires per household per day. Not accepted: household garbage, "
  "remodeling/construction or demolition debris, building materials, chemicals/containers, car or truck parts, fuel tanks, tree logs over 8 in. diameter or 8 ft long, tires with rims, more than 4 tires")
dfee="Free for Detroit residents"
dnote=("City of Detroit DPW Citizen Drop-Off Center for Detroit residents with proper ID (driver's license, state ID or Detroit ID). No commercial vehicles or construction debris. "
  "DPW Solid Waste Division (313) 876-0004. Tire limit and ID list: https://detroitmi.gov/departments/general-services-department/free-dumping-detroiters")
add("Detroit",
  F("Detroit DPW Southfield Yard (bulk, yard waste & tires)","12255 Southfield Rd., Detroit, MI",
    "Mon–Sat; Nov 1–Mar 31: 8am–4pm; Apr 1–Oct 31: 8am–6pm",DDPW,dacc,dfee,dnote,D13),
  F("Detroit DPW J. Fons Yard (bulk, yard waste & tires)","6451 E. McNichols, Detroit, MI",
    "Mon–Fri 8am–4pm; Sat 8am–noon (year round)",DDPW,dacc,dfee,
    dnote+". The paid J-Fons Transfer Station at the same address takes construction debris and commercial vehicles but not tires",D13))
add("Las Vegas",
  F("Republic Services Cheyenne Transfer Station (electronics drop-off)","315 W. Cheyenne Ave., North Las Vegas, NV 89030","Daily 7am–3pm",
    "https://www.republicservices.com/municipality/southern-nevada",
    "Household electronics, TVs, ovens, microwave ovens, jet stream ovens and general kitchen appliances (accepted at no charge, 7 days a week 7am–3pm); refrigerators accepted for a charge",
    "No charge for household electronics, TVs and kitchen appliances; refrigerators charged",
    "Republic Services of Southern Nevada transfer station. Phone 702.599.5624; Republic customer service 702.735.5151. Facility hours: https://www.republicservices.com/municipality/southern-nevada/service-information",D13))
# Re-verified against the official pages on 2026-12-13 (text unchanged from Dec 12): DC DPW special waste page (Dec 12 event now past; no 2027 date posted),
# Henrico Dec 12 (CVWMA page; now past), Bring One for the Chipper Jan 9 2027 (rva.gov press release), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (2026 only), Baltimore Sisson (Aug–Dec 2026 only), SWALCO (twice a month except December). Also Porter Transfer Station HHW (Orange County HHW page)
# and Recology SF HHW (Recology hazardous waste + SF Transfer Station pages) for source-backed answer fills.
REVERIFIED13D=REVERIFIED09|{"Porter Transfer Station HHW","Recology SF Household Hazardous Waste Facility"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED13D: f["checked"]=D13

# --- Dec 14 2026 daily pass additions (each verified against cited official source on 2026-12-14) ---
D14="2026-12-14"
PIMAWM="https://www.pima.gov/asset/691b323c-2055-4e7d-8a10-f5ba649f2575"
pimafee=("Tires free for residents (limit 5 per year, no off-road tires; more than 5: call 520-975-4111); antifreeze, batteries, oil and paint (ABOP) free, 5 gallons max per month; "
  "household waste charged per vehicle/ton (see Pima County fee table)")
pimanote=("Pima County-owned transfer station operated by WM of Arizona under contract with Pima County. Details from the Pima County Waste Services fact sheet (linked from "
  "https://www.pima.gov/landfill-information); hours also posted by WM. Free recycling drop-off. Closed New Year's Day, Presidents Day, Memorial Day, July 4th, Labor Day, Veterans Day, "
  "Thanksgiving and the day after, Christmas Day")
add("Tucson",
  F("Catalina Transfer Station (Pima County: tires & ABOP)","14425 N. Oracle Rd., Tucson, AZ 85739","Mon–Sat 7:30am–3pm; closed Sun",PIMAWM,
    "Residential and commercial bagged household waste, green waste, concrete, dirt, rocks, bricks, furniture, carpet, construction debris; tires (residents, 5 per year free, no off-road tires); "
    "antifreeze, batteries, oil and paint (ABOP); scrap metal and household appliances (residential fees apply); free recycling. Not accepted: hazardous waste, liquid waste, dead animals",
    pimafee,pimanote+". Phone 520-339-9172. Located on Oracle Rd (Hwy. 77) about 3 miles north of Tangerine Rd.",D14),
  F("Sahuarita Transfer Station (Pima County: tires & ABOP)","16605 S. La Cañada Dr., Sahuarita, AZ 85629","Mon–Sat 7:30am–3pm; closed Sun",PIMAWM,
    "Bagged household waste, green waste, construction debris, furniture, carpet, manure and livestock waste, dirt, rocks, concrete and bricks; tires with or without rims (residents, 5 per year free, "
    "no off-road tires); antifreeze, batteries, oil and paint (ABOP); scrap metal and household appliances including refrigerators (residential fees apply; Freon items in designated area, one per household per year); "
    "free recycling. Not accepted: hazardous or liquid waste, dead animals, fencing",
    pimafee,pimanote+". Phone 520-305-8708. One mile south of Sahuarita Road, west of I-19. Pima County's locations page gives the street as South La Cañada Drive; the fact sheet and WM list it as S. La Canada Rd.",D14),
  F("Ryan Field Transfer Station (Pima County: tires & ABOP)","6455 S. Continental Rd., Tucson, AZ 85735","Thu–Sat 7:30am–3pm; closed Sun–Wed",PIMAWM,
    "Bagged household waste; tires with or without rims (residents, 5 per year free, no off-road tires); antifreeze, batteries, oil and paint (ABOP); scrap metal and household appliances such as washers, "
    "dryers and water heaters (residential fees apply); free recycling. Not accepted: commercial waste, dead animals, cactus, palm fronds, furniture, carpet, construction debris, dirt, rocks, concrete, bricks, fencing, refrigerators or items containing Freon",
    "Tires free for residents (limit 5 per year, no off-road tires); ABOP free, 5 gallons max per month; household waste $13.50 per vehicle (Pima County fee table)",
    pimanote+". Phone 520-883-0481. On Continental Rd, about 1/4 mile west of Ryan Airfield off Ajo Way (U.S. 86). Residential only; no commercial waste.",D14),
  F("Pima County Ina Road Waste Tire Collection Facility","5301 W. Ina Rd., Tucson, AZ 85743","Mon–Fri 8am–4pm; closed listed holidays",
    "https://www.pima.gov/588/Waste-Tire-Program",
    "Waste tires: standard on-road tires, non-standard off-road tires, tires with rims",
    "Standard on-road tires $30 per ton (minimum $15); off-road tires $150 per ton (minimum $30); tires with rims $75 per load extra; special handling $75 per load extra",
    "Pima County Waste Tire Collection program, operated by Crumb Rubber Manufacturers (CRM) of America (waste tire generator registration form and disposal manifest on CRM's site). "
    "Closed New Year's Day, MLK Day, Presidents Day, Memorial Day, Independence Day, Labor Day, Veterans Day, Thanksgiving and the Friday after, Christmas. "
    "Address from the Arizona DEQ county-designated waste tire collection site list (https://static.azdeq.gov/wpd/solidwaste/countydesignated_wtcs.pdf). Pima County DEQ 520-724-7400",D14))
add("Phoenix",
  F("Maricopa County Tire Collection Site (Mesa)","11400 E. Pecos Rd., Mesa, AZ 85212","Mon–Sat 6am–3:30pm; closed Sun and holidays",
    "https://www.maricopa.gov/1571/Drop-off-Location-Fees",
    "Waste tires generated in Maricopa County: passenger and light truck tires (automobiles, motorcycles, light trucks, trailers), semi-truck tires; off-the-road (OTR) tires only as non-program tires",
    "Program tires (passenger, light truck, semi) no charge when program requirements are met (business files Arizona DOR Form TR-1); non-program tires (OTR, undocumented, out-of-county, contaminated) not eligible for free disposal",
    "Maricopa County Waste Tire Program site. Phone 480-987-2498; info@maricopacountytireprogram.com. Special handling or contractor-determined disposal arrangements may apply to non-program tires",D14))
# Re-verified against the official pages on 2026-12-14 (text unchanged from Dec 13): DC DPW special waste page (no 2027 date posted),
# Henrico Dec 12 (CVWMA page; past), Bring One for the Chipper Jan 9 2027 (rva.gov press release), Cleveland first-Friday HHW (City page, no specific next date),
# Securis (2026 only), Baltimore Sisson (Aug–Dec 2026 only), SWALCO (twice a month except December). Also Los Reales Sustainability Campus HHW
# (City of Tucson HHW + "What can I bring" pages) for source-backed answer fills.
REVERIFIED14D=REVERIFIED09|{"Los Reales Sustainability Campus HHW"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED14D: f["checked"]=D14

# --- Dec 15 2026 daily pass additions (each verified against cited official source on 2026-12-15) ---
D15="2026-12-15"
add("Boston",
  F("Newton Resource Recovery Center (tires, electronics & batteries)","115 Rumford Ave., Auburndale, MA 02466",
    "Winter hours (Nov 1–Mar 27): Mon–Fri 7am–2:30pm, Sat 9am–1pm; closed Sun and holidays; may close for heavy rain/snow (call 617-796-1000)",
    "https://www.newtonma.gov/?navid=646",
    "Tires (off rim, limit 4 per household per year); used oil, antifreeze and used oil filters; all household and residential vehicle batteries; electronics (computers, laptops, tablets, cell phones, "
    "printers, TVs and monitors, home entertainment equipment); appliances and scrap metal; mercury products (CFLs, fluorescent tubes, thermostats, thermometers); propane and helium tanks, fire extinguishers; "
    "mattresses and box springs; single-stream recycling, cardboard, food scraps, textiles, rigid plastics, block Styrofoam, medical sharps. Latex paint exchange May–October only (not Saturdays); "
    "no oil-based paints or stains (household hazardous waste events only)",
    "TVs and monitors $25 per item; mattresses and box springs $35 per item (pay in advance online or at City Hall; proof of payment required at drop-off); other listed materials no fee stated",
    "City of Newton Department of Public Works, Sustainable Materials Management Division. Newton residents only (material generated from Newton residences); proof of Newton residency required upon request. "
    "Newton businesses may drop off only cardboard and single-stream recycling. Accepted-materials details from the City's Curbside and Drop-off Recycling brochure (updated June 2026, "
    "https://www.newtonma.gov/home/showpublisheddocument/77003/637715379467200000). Customer Service 617-796-1000",D15))
add("Austin",
  F("Hutto Recycling Center (Williamson County)","600 Landfill Road, Hutto, TX 78634",
    "Mon–Fri 7am–5pm; Sat 7am–noon; closed Sun; call for holiday hours",
    "https://www.wm.com/us/en/facilities/williamson-county-landfill",
    "Household batteries (terminals taped); fluorescent, CFL and LED bulbs; water-based/latex paint (up to 10 gallons per day free); used oil (limit 3 gallons per day); scrap metal; aluminum, cardboard, "
    "paper, plastic bottles and containers #1–#5 and #7; refrigerators, freezers and air conditioners (fee). Not accepted: electronics (since April 1, 2025), tires, automotive and lead-acid batteries, "
    "chemicals and household/garden chemicals, gasoline or diesel, oil-based paints, glass, household trash, foam",
    "No fee to use the facility; latex paint beyond 10 gallons $7.50 per gallon; refrigerators, freezers and air conditioners $40 plus fees and taxes",
    "Owned by Williamson County and operated by WM at the entrance to the Williamson County Landfill on F.M. 1660 north of Hutto. Williamson County residential customers only (no commercial customers). "
    "Free reusable paint for residents to pick up. WM's page gives the address as 600 Landfill Road (contact block) and 600 County Road 128 (facility header). Hutto Recycling Center (512) 818-6310 or (512) 846-2756",D15),
  F("Travis County 1431 Citizens Collection Center","2625 Woodall Dr., Cedar Park, TX 78613",
    "Thu–Sat 8am–3:50pm; closed Sun–Wed",
    "https://www.traviscountytx.gov/tnr/environmental-quality/conserve/disposal-recycling",
    "Household trash only. Not accepted: business/commercial waste, household hazardous waste, recycling, appliances, large furniture, mattresses, organic waste (animal carcasses, brush/woody debris), tires",
    "$4.33 (tax included) per cubic yard (roughly a pick-up bed); cash or check only, no credit cards",
    "Travis County Transportation and Natural Resources. Phone 512-998-3781. For other materials the County points to its Recycling & Waste Drop-Off Tool (https://recycle.traviscountytx.gov/)",D15))
add("Oklahoma City",
  F("Moore Recycling Center (rechargeable batteries)","220 N. Telephone Rd., Moore, OK 73160",
    "Gates open 24/7 for self-service; drive-thru bay (Moore residents) Mon, Wed, Thu, Fri 9am–3pm; closed Tue, Sat, Sun",
    "https://www.cityofmoore.com/recycle",
    "Plastics #1 and #2, aluminum and tin, paper, cardboard, cell phone batteries; rechargeable batteries under 11 lb (Ni-Cd, Ni-MH, Li-ion, Ni-Zn, small sealed lead) in the drive-thru center only. "
    "Not accepted: regular (alkaline), car and wet-cell batteries, electronics (cell phones and electronics only at City recycling events), oil, tires, appliances, light bulbs, glass, yard waste, hazardous waste",
    "",
    "City of Moore recycling center. Next City of Moore recycling event (paper shredding and electronics): Saturday, March 27, 2027, 8am–noon. Phone 405-793-4373",D15))
# Re-verified against the official pages on 2026-12-15 (text unchanged from Dec 14 apart from navigation/news widgets): DC DPW special waste page (no 2027 date posted),
# Bring One for the Chipper Jan 9 2027 (rva.gov press release), CVWMA Henrico (past), Cleveland first-Friday HHW (City page), Securis (2026 only),
# Baltimore Sisson (Aug–Dec 2026 only), SWALCO (twice a month except December), nola.gov drop-off ("Recycling Drop-Off Closed For 2027").
# Also Recycle & Reuse Drop-off Center (Austin) for a source-backed answer fill (Travis County disposal & recycling page).
REVERIFIED15D=REVERIFIED09|{"Recycle & Reuse Drop-off Center","Recycling Drop-Off Center"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED15D: f["checked"]=D15

# --- Dec 16 2026 daily pass additions (each verified against cited official source on 2026-12-16) ---
D16="2026-12-16"
add("Nashville",
  F("Anderson Lane Convenience Center","939A Anderson Ln, Madison, TN 37115","Tue–Sat 8:30am–4:30pm (closed Metro holidays)",NSCC,
    "3 bags of household trash (30-gallon max per bag) plus 1 bulk item free; recycling and compostable material drop-off; larger trash/bulky loads by volume. Household hazardous waste, electronics, tires and mattresses go to East or Ezell Pike (electronics and mattresses also Omohundro); no cargo vans or trailers accepted at Anderson",
    "Recycling, compostables and 3 bags + 1 bulk item free; other loads $10 under 1 cu yd or $20 per cu yd (1–8 cu yd); card fee 2.8% (min $1.95)",
    "Metro Nashville Department of Waste Services. Davidson County residents only; show a Tennessee driver's license with a Davidson County address. No commercial vehicles or commercial waste. Hours/locations: https://www.nashville.gov/departments/waste-services/convenience-centers/hours-and-locations. Phone 615-924-2633",D16))
add("San Diego",
  F("Oceanside Household Hazardous Waste Facility (WM, 2880 Industry Street)","2880 Industry Street, Oceanside, CA",
    "By appointment only, twice a month on Saturdays (call WM at (760) 439-2824); times not stated on the City page",
    "https://www.ci.oceanside.ca.us/government/water-utilities/environmental-services-programs/zero-waste-program/for-residents/household-hazardous-waste",
    "Household hazardous waste by appointment: fluorescent light tubes, pool and other chemicals, household cleaners, pesticides, most over-the-counter and prescription medications (no controlled substances), paint, properly packaged sharps, used motor oil, oil filters and antifreeze",
    "",
    "Waste Management's HHW Facility serving the City of Oceanside. Oceanside residents only; proof of residency is required. Free monthly home collection for qualifying seniors and disabled residents (appointment; (800) 449-7587 or (760) 439-2824)",D16))
add("Louisville",
  F("Clark County Recycling District HHW Facility (Charlestown IN)","112 Industrial Way, Charlestown, IN 47111",
    "Office hours Mon, Tue, Thu, Fri 7am–3:30pm; Wed 7am–7pm; call (812) 256-7942 for an appointment before dropping off household hazardous waste",
    "https://www.clarkcounty.in.gov/residents/recycling",
    "Household hazardous waste (HHW) for Clark County, Indiana residents",
    "",
    "Clark County Solid Waste Management District (Clark County Recycling District), across the Ohio River from Louisville. Call (812) 256-7942 for an appointment so staff are available",D16))
# Re-verified against the official pages on 2026-12-16 (text unchanged from Dec 15 apart from navigation/news widgets): DC DPW special waste page (no 2027 date posted),
# Bring One for the Chipper Jan 9 2027 (rva.gov press release), CVWMA Henrico (past; only form field/upcoming-events widget changed), Cleveland first-Friday HHW (City page), Securis (2026 only),
# Baltimore Sisson (Aug–Dec 2026 only), SWALCO (twice a month except December), nola.gov drop-off ("Recycling Drop-Off Closed For 2027").
# Also Under The Sink (Omaha) for a source-backed answer fill (underthesink.org home page).
REVERIFIED16D=REVERIFIED09|{"Recycling Drop-Off Center","Under The Sink"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED16D: f["checked"]=D16

# --- Dec 18 2026 weekly pass additions (each verified against cited official source on 2026-12-18) ---
D18="2026-12-18"
add("Denver",
  F("Douglas County GreenWorks (HHW & electronics, Sedalia)","5675 Delva Way, Sedalia, CO 80135 (next to Core Electric and the Sedalia Landfill)",
    "Mon–Sat 8am–5pm, by reservation (last appointment 4:30pm); closed Sun and County holidays",
    "https://www.douglasco.gov/greenworks/household/",
    "Household hazardous waste: paints and coatings (latex, oil-based, stains, varnishes, aerosol, thinners), automotive fluids (motor oil, oil filters, antifreeze, brake and transmission fluid, small fuel quantities), garden chemicals, household cleaners and chemicals, household batteries (alkaline, lithium, rechargeable, button cell). Electronics recycling: computers, tablets, monitors, TVs (2 per visit, 5 per year), printers, fax machines, keyboards and mice, DVD/VCR players, cell phones, game consoles, stereo equipment and more",
    "Free for Douglas County residents",
    "Douglas County Government GreenWorks. Douglas County residents only; schedule a reservation before dropping off and bring proof of residency (ID or other proof) and the appointment confirmation. HHW limits: containers no larger than 5 gallons for liquids, 10 gallons cumulative per visit; batteries and granular material 20 lb per visit. Electronics details: https://www.douglasco.gov/greenworks/electronics/ . GreenWorks 303-660-7480",D18))
add("Denver",
  F("Veolia Colorado Household Hazardous Waste Recycling Center (Henderson)","9131 E. 96th Avenue, Henderson, CO",
    "April–October: Wednesdays 8am–4pm and one Saturday per month 9am–2pm; November–March: one Wednesday per month 8am–4pm. Appointment required",
    "https://hhwdisposal.com/colorado/",
    "Most household hazardous waste (antifreeze, degreasers, cleaners, insecticides, paints and stains, alkaline/automotive/rechargeable batteries, used motor oil, oil filters, gasoline, solvents, propane cylinders, fire extinguishers and more) and electronics (computers, monitors, laptops, tablets, televisions, keyboards, printers, DVD/VCR players, stereos, game consoles). Not accepted: radioactive material, medical material, DEA controlled substances, explosives, tires, compost, trash, Christmas trees",
    "$30 facility fee plus $1.66 per pound for chemical and electronic waste unless otherwise noted; architectural paints and coatings free; credit cards only",
    "Veolia operator site. Available to Adams and neighboring county residents year-round by appointment (book online or call 303-526-8155). Adams County HHW voucher program (unincorporated Adams County, Bennett, Northglenn): https://adamscountyco.gov/our-county/community-economic-development/environmental-programs/recycling-waste-diversion/",D18))
add("Denver",
  F("Boulder County Hazardous Materials Management Facility (HMMF)","1901 63rd St, Boulder, CO 80301 (west of the Boulder County Recycling Center)",
    "Wed–Sat 8:30am–4pm; Mon closed; Tue closed to residents (business waste by appointment only); Sun closed. Holiday closures listed on the County page",
    "https://bouldercounty.gov/environment/hazardous-waste/management-facility/",
    "Household hazardous waste: auto products (antifreeze, auto and motorcycle batteries, brake fluid, gasoline, diesel, used or unused oil, oil filters), all alkaline, rechargeable and button cell batteries, cleaners, e-cigarettes and vape devices, hobby products, household products (aerosols, CFLs, fluorescent tubes, mercury thermometers, pool chemicals), lawn and garden chemicals, paint (latex and oil-based, lacquers, stains, varnishes), sharps in approved containers. Not accepted: computers and electronic equipment, appliances, asbestos, fire extinguishers, large propane tanks",
    "No charge to residents of Boulder County, Broomfield City and County, and the Town of Erie; voluntary cash donations accepted. Businesses pay a fee",
    "Boulder County Government. Appointments are not required to drop off materials (residents); business waste by appointment on Tuesdays. Containers larger than 5 gallons are not accepted. 720-564-2251. Accepted items: https://bouldercounty.gov/environment/hazardous-waste/accepted/ ; fees: https://bouldercounty.gov/environment/hazardous-waste/frequently-asked-questions/",D18))
add("Denver",
  F("Denver Arapahoe Disposal Site (DADS) recycling drop-off (tires & e-waste)","3500 South Gun Club Road, Aurora, CO 80018",
    "Mon–Fri 6am–7:30pm; Sat 7am–5pm; Sun closed (WM). Closed New Year's Day, Memorial Day, Independence Day, Labor Day and Thanksgiving; call ahead on some holidays",
    "https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Public-Health-Environment/Environmental-Quality/Environmental-Land-Use-and-Planning/Facilities-and-Sites",
    "Recycling drop-off: asphalt shingles, electronic waste, scrap metal, single stream, white goods and whole tires (City page). WM: single stream recycling at no charge; other items including appliances, tires and electronic waste accepted for an additional charge. The facility cannot accept hazardous or liquid waste",
    "Single stream recycling free; appliances, tires and electronic waste for an additional charge (WM); call 720-876-2624 for fees",
    "City and County of Denver owns the DADS landfill; Waste Management of Colorado operates it. WM location details (hours, fees): https://www.wmsolutions.com/locations/details/id/53",D18))
add("Las Vegas",
  F("Republic Services Henderson Transfer Station (electronics drop-off)","560 Cape Horn Dr, Henderson, NV 89011",
    "Daily 7am–3pm",
    "https://www.republicservices.com/municipality/southern-nevada",
    "Household electronics, TVs, ovens, microwave ovens, jet stream ovens and general kitchen appliances (accepted at no charge, 7 days a week 7am–3pm); refrigerators accepted for a charge",
    "No charge for household electronics, TVs and kitchen appliances; refrigerators charged",
    "Republic Services of Southern Nevada transfer station; the Henderson HHW drop-off also operates here on scheduled HHW days. Phone 702.599.5768; Republic customer service 702.735.5151. Facility hours: https://www.republicservices.com/municipality/southern-nevada/service-information",D18))
# Re-verified against the official pages on 2026-12-18 (text unchanged from Dec 16 apart from a share-widget label on the CVWMA Henrico page): DC DPW special waste page and its Eventbrite list (no 2027 date posted),
# Bring One for the Chipper Jan 9 2027 (rva.gov press release), CVWMA Henrico (past), Cleveland first-Friday HHW (City page), Securis (2026 only),
# Baltimore Sisson (Aug–Dec 2026 only), SWALCO (twice a month except December), nola.gov drop-off ("Recycling Drop-Off Closed For 2027").
# Also source-backed answer fills: St. Louis County HHW South/North (hhwstl.com FAQ), River City Recycling & Transfer Station (wasteline.org),
# Household Chemicals & Computer Recycling Facility Chicago and Cherry Creek Recycling and Compost Drop-off (their own pages).
REVERIFIED18D=REVERIFIED16D|{"St. Louis County HHW – South","St. Louis County HHW – North","River City Recycling & Transfer Station (Omaha bulky drop-off)","Household Chemicals & Computer Recycling Facility","Cherry Creek Recycling and Compost Drop-off"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED18D: f["checked"]=D18

# --- Dec 25 2026 weekly pass additions (each verified against cited official source on 2026-12-25) ---
D25="2026-12-25"
HIED="Covered electronic devices under Hawaii's Electronic Device Recycling and Recovery Law: computers, monitors, laptops, tablets and e-readers, printers, TVs (9 in. screen or larger), fax machines, VCRs, DVD players and recorders, portable digital music players, household routers and modems, and peripherals (keyboards, mice, cords, power supplies and adapters, computer or TV speakers and sound bars, video game consoles)"
add("Honolulu",
  F("T&N Computer Recycling (Ala Loa Street, Kaneohe)","Ala Loa Street (behind Windward Mall-Regal Theaters), Kaneohe, HI 96744",
    "Mon–Fri 9:15am–4:45pm; Sat 8am–3:30pm; closed for lunch 12:30–1pm",
    "https://health.hawaii.gov/ewaste/e-waste-collection-locations/",HIED,"",
    "Listed by the Hawaii State Department of Health as an Oahu collection location for covered electronic devices; T&N also has listed locations at 1436 S Beretania Street, 548 Kapahulu Avenue and 693 North King Street, Honolulu. (808) 371-0281. T&N's own drop-off page (https://www.tncomputerrecycling.com/gallery) lists its Kaneohe site as 47-703 Kamehameha Hwy, Kaneohe, open Wed–Sat; call to confirm the address before visiting",D25))
add("Minneapolis",
  F("Minneapolis South Transfer Station (tires & electronics)","2850 20th Ave S, Minneapolis, MN 55407",
    "Tue–Fri 12:30–7:30pm; Sat 8:30am–3:30pm (stops accepting items 7:15pm Tue–Fri and 3:15pm Sat; closes early before some major holidays)",
    "https://www.minneapolismn.gov/resident-services/garbage-recycling-cleanup/garbage/garbage-drop-off-site/drop-off-items-and-fees/",
    "Household garbage and furniture, large recyclable items, household appliances and electronics, mattresses and box springs, scrap metal, shingles, building materials, tires (limit of eight per voucher). Do not bring: asbestos, automobile parts, dirt and sod, fire damaged items, hazardous materials, liquids, paint or paint cans, railroad ties, yard waste",
    "City garbage customers use vouchers (up to six cleanup vouchers and two tire vouchers a year); extra fees go on the utility bill if over the voucher limit, e.g. appliance, electronic item or mattress $25 each, tires $6 each (17 in. or smaller). Without City garbage service but with a Minneapolis water bill: pay-per-use pass, $15 administrative fee, $40 minimum. No cash, checks or credit cards at the station",
    "City of Minneapolis Solid Waste & Recycling. For City customers only: you must have City garbage or water service. Call 612-673-2917 during office hours (Mon–Fri 8am–4:30pm) to request a voucher or pass before going; show a current state-issued ID. Commercial vehicles (USDOT registration) not allowed. Vouchers: https://www.minneapolismn.gov/resident-services/garbage-recycling-cleanup/garbage/garbage-drop-off-site/garbage-vouchers/",D25))
add("Indianapolis",
  F("RecycleForce (electronics drop-off)","816 N. Sherman Drive, Indianapolis, IN 46201",
    "Mon–Fri 8:30am–4pm; Sat 9am–1pm (drop off only)",
    "https://www.recycleforce.org/materials-we-recycle",
    "Electronics, basically anything with a cord: computers, laptops, monitors, TVs (CRT, flatscreen, projection), printers, scanners, fax machines, cell phones, game systems, VCRs/DVD players, copiers, toner cartridges and more; refrigerators, freezers, air conditioners and dehumidifiers; metals, residential Styrofoam (limited quantities), cardboard and paper, plastic bottles, jugs and tubs, metal cans, glass jars. Not accepted: paint or other household hazardous waste, smoke detectors, items contaminated with chemicals, food waste or trash",
    "Free except TVs and monitors (requested donation $25) and refrigerant-bearing devices such as refrigerators, freezers, air conditioners and dehumidifiers (requested donation $20)",
    "RecycleForce, a nonprofit electronics recycler (Indiana E-Waste Registered Recycler). The City of Indianapolis ToxDrop page (https://www.indy.gov/activity/hazardous-waste-dropoff-sites) says residents can also drop off electronics directly at RecycleForce's facility during its normal hours. Drop-off at the southwest corner of the building; honk and an employee will help unload. 317.532.1367",D25))
# --- Dec 29 2026 pass additions (each verified against cited official government or operator source on 2026-12-29) ---
D29B="2026-12-29"
add("Atlanta",
  F("Keep North Fulton Beautiful Recycling Center (Sandy Springs)","470 Morgan Falls Road, Sandy Springs, GA 30350",
    "Mon, Tue, Thu, Fri & Sat 9am–5pm; closed Wed (processing day) and Sun; closed New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving and Christmas; closed when Fulton County Schools are closed",
    "https://keepnorthfultonbeautiful.org/what-we-do-%26-dont-accept",
    "Electronics: cell phones, laptops, tablets, miscellaneous electronics, electronic appliances, computer accessories, printer cartridges, VHS/CDs; TVs and monitors (fee); batteries: single-use alkaline, car batteries and vapes, power tool batteries (fee); fluorescent bulbs (fee); paint (fee); car tires (fee); refrigerant appliances such as window AC units, dehumidifiers, refrigerators and freezers (fee); scrap metal, cardboard, glass bottles and jars, paper, plastics #1, #2 and #5, cooking fats, oils and grease. Not accepted: hazardous chemicals (gasoline, pesticides, cleaning fluid), aerosol cans, Styrofoam, mattresses, yard waste",
    "Recyclables and most electronics free to drop off. Fees: CRT TVs $30; LCD TVs 60 in. and up $25, under 60 in. $15; computer monitors $5; printers $5 tabletop, $20 floor model; single-use alkaline, car batteries and vapes 10 cents each or $2 per lb; power tool batteries $3 each; paint $25 per 5-gallon bucket, $5 per 1-gallon can, $2 for quarts, pints and spray cans; car tires $7 each; refrigerant recovery $30 per unit",
    "Keep North Fulton Beautiful, the Keep America Beautiful affiliate that runs the Sandy Springs recycling center; the City of Sandy Springs says it partners with Keep North Fulton Beautiful for recycling services, including electronics recycling (https://www.sandyspringsga.gov/garbage-recycling/). Pay at the office window before dropping off fee items. Hours, address and closures: https://keepnorthfultonbeautiful.org/contact-us. (470) 990-9906",
    checked=D29B),
  F("Roswell Recycling Center","11570 Maxwell Road, Alpharetta, GA 30009",
    "Tue–Sat 8:30am–5pm; closed Sun, Mon and holidays",
    "https://www.roswellgov.com/facilities/roswell-recycling-center/",
    "Plastic, paper, metal and glass; appliances, tires, batteries, cell phones, printer cartridges, electronics, televisions, motor oil and antifreeze; paint (fees apply). Not accepted: chemicals and fuels (household hazardous waste), single-use alkaline batteries, mattresses and box springs, rear projection or wood console televisions, porcelain, wood or other construction debris, spray paint cans",
    "Residential fees: paint $3.82 per gallon; tires $2 each off the rim, $5 each on the rim; televisions (flat screen or CRT) $5 each; computer (flat screen or CRT) $5 each; fluorescent bulbs $1 each; appliances containing refrigerant/Freon $25 each. Business fees differ. Cash, check, credit or debit",
    "City of Roswell facility. Services are currently limited to City of Roswell residents and businesses only; a photo ID showing an address within Roswell city limits is required. Roswell businesses may visit Wednesday through Friday; there is a fee for business use. Paint: maximum of 2 five-gallon containers or 10 containers up to 1 gallon per residency per day, liquid latex and/or oil-based paint in original labeled containers. (770) 442-8822",
    checked=D29B))
add("Denver",
  F("Eco-Cycle/City of Boulder Center for Hard-to-Recycle Materials (CHaRM)","6400 Arapahoe Rd., Boulder, CO 80303",
    "Mon–Sat 9am–5pm; closed Sun. Holiday hours: closed Fri Dec 25, Sat Dec 26, Fri Jan 1 and Sat Jan 2; closes early at 1pm on Thu Dec 31 and at 4pm on Fri Jan 8",
    "https://ecocycle.org/charm/",
    "Hard-to-recycle materials including electronics: computers, mobile phones and tablets; displays, monitors and TVs; printers and miscellaneous electronics; small plastic appliances; cables and wire; printer cartridges; plus scrap metal, refrigerant appliances, smoke detectors, fire extinguishers, mattresses, rigid white foam, plastic bags and film, and more. Not accepted: automotive tires (only bicycle tires or tubes)",
    "$3 facility fee per vehicle or walk-up customer (waived for customers arriving by bicycle), rising to $4 per vehicle on January 4, 2027; some materials have additional item fees, e.g. displays, monitors, TVs, printers and miscellaneous electronics. Computers, mobile phones and tablets have no item fee. Fee chart: https://ecocycle.org/services-and-facilities/charm/what-we-accept/",
    "Eco-Cycle nonprofit facility co-located with Resource Central on Recycle Row. CHaRM does not take appointments; visit anytime during business hours. Businesses can contact hauling@ecocycle.org about bulk rates and business accounts. (303) 444-6634",
    checked=D29B),
  F("SustainAbility Hard-To-Recycle Center (Arvada)","6340 W 56th Ave, Arvada, CO 80002",
    "Mon–Thu 9am–4pm; Fri–Sat 9am–3pm; Sun closed. Closed Dec 25, Dec 26 and Jan 1, 2027; may close in inclement weather, call ahead",
    "https://www.sustainability-recycling.com/hard-to-recycle",
    "Electronics (mixed electronics, flat screen TVs and monitors, CRT screens and monitors; limit 10 CRTs per customer per day); paint (interior and exterior latex, acrylic, oil-based, enamel, stains, primers, varnishes and similar; limit 30 containers per customer per day); mattresses and box springs; ink and toner; CDs, DVDs, VHS and cassette tapes; compost and vegetable oil (Arvada only). Not accepted: batteries, light bulbs, oil, gas, hazardous waste, broken CRT screens; paint thinners, solvents, aerosol paints, auto and marine paints",
    "Computers, laptops, cell phones and tablets free; mixed e-waste $0.40/lb; screens $0.59/lb; paint $0.50 per container handling fee; mattresses $30 each. The page also notes \"no fee after $2 entrance fee\". Payment at drop-off: cash, checks and credit cards",
    "SustainAbility Recycling operator site, open to the public during operating hours; no appointment needed. The City of Arvada says it partners with SustainAbility for hard-to-recycle items (https://www.arvadaco.gov/716). Hours, address and closures: https://www.sustainability-recycling.com/contact. 303.425.9226",
    checked=D29B))
add("New Orleans",
  F("The Green Project (paint recycling drop-off)","2831 Marais Street, New Orleans, LA 70117",
    "Paint drop-off Thu–Sat 11am–5pm, via the double doors on Press St. by the marble yard",
    "https://www.thegreenproject.org/paint-recycling",
    "Usable latex and water-based paint for recycling. Not accepted: oil-based paints, stains or spray paint; paint that is hardened, dried out or not usable; cans less than 1/3 full",
    "Limit 10 gallons per drop-off per household or business; households or businesses dropping off 11 or more gallons may make a $1 donation for every additional gallon",
    "The Green Project, a nonprofit in the St. Roch neighborhood. Paint must be in its original container with a readable label and in usable condition. (504) 945-0240",
    checked=D29B))


# Dec 30 2026: verified official Detroit and Nashville metro drop-off additions
D30="2026-12-30"
add("Detroit",
  F("Detroit DPW Davison Yard (bulk, yard waste & tires)","7901 W. Davison, Detroit, MI",
    "Mon–Sat; Apr 1–Oct 31 8am–6pm, Nov 1–Mar 31 8am–4pm",
    "https://detroitmi.gov/departments/department-public-works/refuse-collection/bulk-yard-waste/free-citizen-bulk-drop-centers",
    "Bulk waste (up to 1,000 lb or 1 cu yd per person per day), yard waste, and up to 4 tires without rims. Not accepted: household garbage, remodeling/construction/demolition debris, building materials, chemicals/containers, car or truck parts, fuel tanks, tires with rims, more than 4 tires, tree logs over 8 in. diameter or 8 ft long",
    "Free for Detroit residents",
    "Detroit residents with proper ID; no commercial vehicles or construction debris. (313) 876-0004",
    checked=D30),
  F("Washtenaw County HHW Center (Salem Township / Northville)","10843 Five Mile Road, Northville, MI 48168",
    "Tue–Thu by appointment only",
    "https://www.washtenaw.org/287",
    "Liquid latex paint, oil-based paint (liquid or dry), paint thinners, stains and varnishes; motor oil, antifreeze, gasoline and other automotive fluids; household, lithium and automotive (lead-acid) batteries; CFL/LED/fluorescent bulbs up to 4 ft; aerosols, flammables, cleaning/pool/photo chemicals, compressed gases (up to 20 lb: propane, butane, CO2, MAPP, refrigerants), cooking oil, fire extinguishers, mercury devices, medical sharps, smoke/CO detectors, handheld devices with built-in batteries (cell phones, tablets, MP3 players), and pesticides. Not accepted: tires, TVs, laptops, monitors, printers, cords/wires, appliances, medications, construction waste, trash, recyclables",
    "",
    "Serves Washtenaw County, Northville Township, and City of Northville residents (pesticides accepted from any Michigan resident or business under MDARD Clean Sweep). Limit 50 gallons per load; no commercial waste other than Clean Sweep pesticides. 734-222-3950",
    checked=D30))
add("Nashville",
  F("Grassland Convenience Center (Williamson County)","1495 Sneed Road, Franklin, TN 37069",
    "Mon–Fri 9am–5pm; Sat–Sun 7am–3pm (closed listed county holidays)",
    "https://www.williamsoncounty-tn.gov/1846/Convenience-Centers",
    "E-waste collection site (will not accept flatscreen TVs at this time); residential used motor oil and used cooking oil; residential metal, cans, aluminum, plastic bottles/jugs (no plastic bags), glass, writing/printing paper, cardboard; residential household garbage, brush (3 ft or less) and residential C&D waste; Spring Back mattress collection; attended Goodwill Donation Express Center",
    "Free for Williamson County residents",
    "Williamson County residents only; all drivers must have a valid physical driver's license to enter. No commercial waste or rental property waste. Tennessee Tarp Law applies. (615) 371-1697",
    checked=D30))

# Dec 31 2026: re-verify the five top-10 facility pages against their official sources (text unchanged):
# Detroit DPW J. Fons Yard (detroitmi.gov bulk drop centers + Free Dumping for Detroiters), Anderson Lane Convenience Center
# (nashville.gov convenience centers + hours and locations), Travis County 1431 Citizens Collection Center (traviscountytx.gov),
# Hutto Recycling Center (WM Williamson County Landfill page), Pima County Ina Road Waste Tire Collection Facility (pima.gov/588).
D31="2026-12-31"
REVERIFIED31={"Detroit DPW J. Fons Yard (bulk, yard waste & tires)","Anderson Lane Convenience Center",
  "Travis County 1431 Citizens Collection Center","Hutto Recycling Center (Williamson County)",
  "Pima County Ina Road Waste Tire Collection Facility"}
for m in M:
    for f in m["facilities"]:
        if f["name"] in REVERIFIED31: f["checked"]=D31

# Dec 31 2026: new verified listings from official City of Detroit and Williamson County, TN pages
add("Detroit",
  F("Detroit DPW Household Hazardous Waste (HHW) Receiving Facility","2000 E. Ferry Street (near I-75 and I-94)",
    "Every Thursday 7:30am–2pm; every fourth Saturday of the month 8am–2pm",
    "https://detroitmi.gov/departments/department-public-works/refuse-collection/household-hazardous-waste-information",
    "Paint and paint products, aerosol cans, pesticides/herbicides, alkaline and auto batteries, fluorescent tubes, propane cylinders, mercury, corrosives (acids, bases), medical sharps, medicine (OTC), furniture polish, floor care products, gasoline, lighter fluid, kerosene, oil, antifreeze, fuel, pool chemicals, oxidizers, fire extinguishers, smoke detectors, and electronics (computer monitors, keyboards, microwave, mouse, computer terminals, laptop computers, printers, fax machines, scanners, cable boxes, cell phones, typewriters, televisions, DVDs/VCRs, gaming units). Not accepted: commercial waste, air conditioning units, ammunition or explosives, appliances, construction materials or debris, controlled substances, lab chemicals, miscellaneous car parts, non-standard gases, radioactive material, shock-sensitive materials, standard household trash, yard waste, unknown/unidentified gases",
    "There is no charge",
    "City of Detroit DPW. Open to Detroit residents only. (313) 923-2240. Facility page: https://detroitmi.gov/node/6481",
    checked=D31))
add("Nashville",
  F("Landfill Convenience Center (Williamson County)","5750 Pinewood Road, Franklin, TN 37064 (at the Williamson County Landfill)",
    "Mon–Fri 9am–5pm; Sat–Sun 7am–3pm (closed listed county holidays)",
    "https://www.williamsoncounty-tn.gov/1846/Convenience-Centers",
    "Special waste: residential automotive batteries, residential latex based paint, residential anti-freeze, and residential automotive tires (limit: 6 per household per day); eWaste Collection Site (will not accept flatscreen TVs at this time); Spring Back mattress collection; residential used motor oil and used cooking oil; residential metal, cans, aluminum, plastic bottles/jugs (no plastic bags), glass, writing/printing paper, cardboard; residential household garbage, brush (3 ft or less) and residential C&D waste",
    "Free for Williamson County residents",
    "Williamson County residents only; all drivers must have a valid physical driver's license to enter. No commercial waste or rental property waste. Tennessee Tarp Law applies. Unattended Goodwill clothing donation bin. (615) 790-0742",
    checked=D31),
  F("Nolensville Convenience Center (Williamson County)","1525 Owen Road, Brentwood, TN 37027",
    "Mon–Fri 9am–5pm; Sat–Sun 7am–3pm (closed listed county holidays)",
    "https://www.williamsoncounty-tn.gov/1846/Convenience-Centers",
    "E-waste collection site (will not accept flatscreen TVs at this time); Spring Back mattress collection; residential used motor oil and used cooking oil; residential metal, cans, aluminum, plastic bottles/jugs (no plastic bags), glass, residential cardboard; residential household garbage, brush (3 ft or less) and residential C&D waste; attended Goodwill Donation Express Center",
    "Free for Williamson County residents",
    "Williamson County residents only; all drivers must have a valid physical driver's license to enter. No commercial waste or rental property waste. Tennessee Tarp Law applies. (615) 776-2717",
    checked=D31))

# Jan 1 2027 weekly pass: new verified listings and updated event dates
J01="2027-01-01"
add('Cleveland', F('Berea Service Garage (computers, tires & HHW)', '400 Barrett Road, Berea, OH', 'Drop-off days in 2027: May 14–15 and Sep 17–18; call for hours', 'https://cuyahogarecycles.org/recycle-in/berea/', 'Computer equipment and cell phones (no TVs); scrap automotive tires (20 in. or less, no tires on rims; two per household); fluorescent bulbs; household hazardous waste (no latex paint)', '', 'City of Berea Service Department. No businesses; proof of residency is required. (440) 826-5853. Listed by the Cuyahoga County Solid Waste District.', checked=J01))
add('Richmond', F('Parker Field Annex Recycling Drop-Off', '1710 Robin Hood Road, Richmond, VA', '7am–dusk', 'https://cvwma.com/cvwma-locations/richmond/', 'Cardboard, mixed paper, aluminum and steel cans, food and beverage cartons, glass bottles and jars, and plastic bottles, jugs and tubs (clean and free of food waste). Not accepted: plastic bags, plastic bagged recyclables, Styrofoam, food-contaminated items, sheets or balls of aluminum foil, shredded paper, hoses or cords', '', 'CVWMA drop-off recycling container in the City of Richmond.', checked=J01))
add('New Orleans', F('Glass Half Full French Quarter Recycling Drop-Off (New Orleans Jazz Museum)', '400 Esplanade Ave, New Orleans, LA 70116', 'Tue 11am–2:30pm', 'https://glasshalffull.co/fq-recycling', 'Glass; plastics #1 and #2; aluminum; cardboard/paper. All materials must be clean and dry', 'Free of charge for residents', 'Operated by Glass Half Full with the French Quarter Management District. Crush aluminum cans and break down cardboard boxes. Glass Half Full is listed for glass recycling in the City of New Orleans Local Recycling Options list (https://nola.gov/nola/media/311/Files/Local-Recycling-Options.pdf).', checked=J01))
add('Honolulu', F('Office Depot (e-waste drop-off, Dillingham Boulevard)', '1505 Dillingham Boulevard, Honolulu, HI 96817', 'call 808-845-5784', 'https://health.hawaii.gov/ewaste/e-waste-collection-locations/', 'E-waste: computers, monitors, laptops, tablets and e-readers, printers, televisions and other covered electronic devices and peripherals listed by the Hawaii Department of Health', '', 'Listed by the Hawaii State Department of Health as a City & County of Honolulu (Oahu) e-waste collection location. Call first: 808-845-5784.', checked=J01))
add('Riverside', F('Badlands Landfill (tires, Moreno Valley)', '31125 Ironwood Avenue, Moreno Valley, CA 92555', 'Mon–Sat 6am–4:30pm; gates close promptly at closing time; closed on designated holidays', 'https://rcwaste.rivco.gov/tires', 'Passenger/light duty tires from residential customers only (limit five per residential customer per day); routine refuse. No commercial tires, out-of-county tires, equipment tires or oversize tires. Landfills do not accept hazardous waste.', '$6.00 surcharge per tire; landfill gate fees may also apply', 'Operated by the Riverside County Department of Waste Resources. Separate tires from other solid waste. Tires may be refused to prevent the landfill from exceeding tire storage limits. Hours: https://rcwaste.rivco.gov/routine-waste ; fees: https://rcwaste.rivco.gov/landfill-fees', checked=J01))
add('Chicago', F('Cook County CHaRM Center (electronics, South Holland)', '15800 State St., South Holland, IL 60473', 'Tue 8am–noon; Thu 1–5pm; 2nd & 4th Sat 9am–1pm; may close in inclement weather', 'https://www.cookcountyil.gov/CHaRMCenter', 'Electronics, computers and televisions (including TVs); household paper and cardboard, plastic, metal and glass recycling; clothing and textiles; some toys; #6 polystyrene. Commercial and industrial waste is not accepted.', 'Free for Cook County residents', 'Cook County partnership with South Suburban College. North side of campus in the overflow parking lot; enter at the traffic signal on State Street. No drop-offs outside operating hours.', checked=J01))
J01_EDITS=[('OH|Cleveland|Bay Village Service Garage (HHW drop-off)', 'hours', 'Seasonal: last Friday of each month, March–October, 7:30am–3pm; 2026 Saturday drop-offs Apr 25 and Sep 26, 8am–noon. No drop-off dates in January, February, November or December', '2027 (checked 2027-01-01): last Friday of each month, March–October, 7:30am–3pm; additional drop-offs May 1 and Sep 25, 2027, 9am–noon. No drop-off dates in January, February, November or December', True), ('OH|Cleveland|Euclid Service Garage (HHW drop-off)', 'hours', 'Seasonal (2026): Mar 8–13, Jun 7–12 and Sep 13–18, 8am–3pm. All 2026 windows have passed; the District has not posted 2027 dates yet', 'Seasonal (2027): Mar 8–12, Jun 7–11 and Sep 13–17, 8am–3pm', True), ('OH|Cleveland|North Olmsted Service Garage (HHW drop-off)', 'hours', 'Seasonal (2026): Apr 20–25, Jul 20–25 and Oct 19–24; Mon–Fri 7am–3pm, Sat 9am–noon. All 2026 windows have passed; the District has not posted 2027 dates yet', 'Seasonal (2027): Apr 19–24, Jul 19–24 and Oct 18–23; Mon–Fri 7am–3pm, Sat 9am–noon', True), ('OH|Cleveland|Garfield Heights Service Garage (scrap tires & HHW drop-off)', 'hours', 'Scrap tires: year-round, Mon–Fri 7:30am–3pm. HHW (2026): May 4–8, May 11–15, Sep 8–11 and Sep 14–18, Mon–Fri 7:30am–3pm. All 2026 HHW windows have passed; the District has not posted 2027 dates yet', 'Scrap tires (2027): Sep 20–Oct 8, Mon–Fri 7:30am–3pm. HHW (2027): May 3–14 and Sep 6–17, Mon–Fri 7:30am–3pm', True), ('OH|Cleveland|Middleburg Heights Service Department (computers, tires & HHW)', 'hours', 'Computer equipment and scrap tires: year-round, Wed & Fri 8am–3pm. HHW (2026): Sat Apr 25 9am–noon; Fri Aug 14 and Fri Oct 30 8am–3pm. All 2026 HHW dates have passed; the District has not posted 2027 dates yet', 'Computer equipment and scrap tires: year-round, Wed & Fri 8am–3pm. HHW (2027): Sat May 1, 9am–noon; Fri Aug 13 and Fri Oct 29, 8am–3pm', True), ('VA|Richmond|Securis First Saturday Electronics Recycling (CVWMA)', 'hours', "First Saturday of each month, 10am–2pm (the Dec 5, 2026 event has been held; Securis's published schedule covers 2026 only and lists no 2027 dates yet)", 'First Saturday of each month, 10am–2pm (CVWMA lists Jan 2, Feb 6 and Mar 6, 2027; the Dec 5, 2026 event has been held)', False), ('MA|Boston|Zero Waste Day Drop-Off – Millennium Park', 'hours', 'Event: Sat Nov 21, 2026, 8:30am–noon', 'Event: Sat Jun 26, 2027, 8:30am–noon. Also at this address: Sat Aug 14, 2027, 8:30am–noon', False), ('MO|Kansas City|City of Olathe Household Hazardous Waste Facility', 'hours', 'By appointment only: Wed–Fri 10am–6pm; Sat 8am–2pm. Monthly no-appointment HHW drop-off event (next: Sat Dec 12, 2026, 8am–2pm; electronic waste not accepted at the event)', 'By appointment only: Wed–Fri 10am–6pm; Sat 8am–2pm. Monthly no-appointment HHW drop-off event (the Dec 12, 2026 event has been held; check the City page for the next date; electronic waste not accepted at the event)', False), ('AZ|Phoenix|Mesa Household Hazardous Materials Facility (tires & e-waste)', 'hours', "Wed–Sat 7am–2pm; closed Sun–Tue and City holidays (2026–27 closures still ahead: Christmas Eve, Christmas Day, New Year's Day 2027)", "Wed–Sat 7am–2pm; closed Sun–Tue and City holidays (listed closures: Christmas Eve and Christmas Day 2026, both past; New Year's Day 2027)", False), ('OH|Columbus|SWACO Recycling Convenience Center', 'accepts', 'Tires (fee); car batteries; motor oil, oil filters and antifreeze; electronics: CRT and flat computer monitors, CRT and LCD TVs (fees), household electronics including cell phones, printers and VCRs, string lights; household batteries including alkaline and lithium-ion, and power batteries; paint: latex, oil-based and spray paint; fluorescent bulbs and CFLs; appliances (including Freon appliances); fats, oils and grease; food scraps; select yard waste; scrap metal; bicycles; Styrofoam; paper shredding; mattresses and box springs (until Nov 30, 2026); basic recycling (cardboard, paper, cartons, glass, cans, plastic bottles). Not accepted: soil or dirt, treated wood', 'Tires (fee); car batteries; motor oil, oil filters and antifreeze; electronics: CRT and flat computer monitors, CRT and LCD TVs (fees), household electronics including cell phones, printers and VCRs, string lights; household batteries including alkaline and lithium-ion, and power batteries; paint: latex, oil-based and spray paint; fluorescent bulbs and CFLs; appliances (including Freon appliances); fats, oils and grease; food scraps; select yard waste; scrap metal; bicycles; Styrofoam; paper shredding; mattresses and box springs (limited-time recycling, per SWACO on 2027-01-01; must be dry and free of bedbugs, mold, blood or excessive staining); basic recycling (cardboard, paper, cartons, glass, cans, plastic bottles). Not accepted: soil or dirt, treated wood', False), ('OH|Cleveland|Middleburg Heights Service Department (computers, tires & HHW)', 'notes', "City of Middleburg Heights Service Department. Shredding events in 2026 were June 6, Aug 15 and Nov 7 (all held). the District says most communities accept waste only from their own residents, so call the city before going. Cuyahoga County Solid Waste District HHW program (Ohio): free to all Cuyahoga County households; examples include oil- or solvent-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals and household cleaners. The District's own facility is not open to the public.", "City of Middleburg Heights Service Department. Shredding events in 2027: Apr 17, Jun 5 and Oct 16, 9am–noon. the District says most communities accept waste only from their own residents, so call the city before going. Cuyahoga County Solid Waste District HHW program (Ohio): free to all Cuyahoga County households; examples include oil- or solvent-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals and household cleaners. The District's own facility is not open to the public.", True), ('MA|Boston|Zero Waste Day Drop-Off – Millennium Park', 'notes', "Boston residents only; photo ID, utility bill or lease. Rescheduled from Sept 26. The Nov 21, 2026 event has been held, and as of Nov 26, 2026 the City's Zero Waste Days page says there are no related events available; no next date is posted.", 'Boston residents only; photo ID, utility bill or lease. The Nov 21, 2026 event has been held. Boston also lists 2027 Zero Waste Days on May 15 and Sep 25, 2027 at a different location (200 Frontage Road entrance, Central DPW Facility): https://www.boston.gov/departments/public-works/zero-waste-day (checked 2027-01-01).', False), ('NV|Las Vegas|Republic Services HHW – Henderson', 'notes', "HHW drop-off is Wednesday–Saturday 9am–1pm on South Valley weeks of Republic Services' rotating 2026 calendar (remaining 2026: Dec 9–12 and Dec 23–26), closed all holidays, at the Henderson Transfer Station. Household waste only: limit 40 lbs dry or 15 gallons liquid; gasoline 5 gallons. Recycling is accepted Monday–Sunday 7am–3pm. Phone 702.599.5768. 2026 calendar: https://www.republicservices.com/sites/default/files/legacy_documents/Muni/Southern%20Nevada/2026-HHW-Calendar.pdf", "HHW drop-off is Wednesday–Saturday 9am–1pm on South Valley weeks of Republic Services' rotating 2026 calendar (the final listed 2026 dates, Dec 9–12 and Dec 23–26, have passed; confirm current HHW dates with Republic Services before going), closed all holidays, at the Henderson Transfer Station. Household waste only: limit 40 lbs dry or 15 gallons liquid; gasoline 5 gallons. Recycling is accepted Monday–Sunday 7am–3pm. Phone 702.599.5768. 2026 calendar: https://www.republicservices.com/sites/default/files/legacy_documents/Muni/Southern%20Nevada/2026-HHW-Calendar.pdf", False)]
J01_EDITS.append(('OH|Cleveland|Garfield Heights Service Garage (scrap tires & HHW drop-off)', 'accepts', 'Year-round: scrap tires (automotive only, 20 in. or less, no rims). Seasonal: Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint', 'Seasonal (2027, Sep 20–Oct 8): scrap tires (automotive only, 20 in. or less, no rims). Seasonal: Household hazardous waste (oil-based paint, solvents, automotive fluids, aerosols, pesticides, pool chemicals, household cleaners). No latex paint', True))
for _key,_field,_old,_new,_full in J01_EDITS:
 _st,_city,_name=_key.split('|',2)
 _m=next(m for m in M if m['st']==_st and m['city']==_city)
 _f=next(f for f in _m['facilities'] if f['name']==_name)
 assert _f[_field]==_old,(_key,_field)
 _f[_field]=_new
 if _full:_f['checked']=J01
for _m in M:
 if _m['city']=='Honolulu':
  assert _m['note']=='Household chemical HHW is appointment-only at city drop-off events (200-appointment cap). The final 2026 event was held Sat Nov 7; 2027 dates are TBD. Call (808) 768-3201 or email hhw@honolulu.gov. Source: https://www.honolulu.gov/env/ref/hhw-2/ (checked 2026-11-10)'
  _m['note']='Household chemical HHW is appointment-only at city drop-off events (200-appointment cap). The final 2026 event was held Sat Nov 7; 2027 events: Jan 9 (registration closed as of Jan 1, 2027), Mar 13, May 1, Jul 10, Sep 4, Oct 2 and Nov 6. Call (808) 768-3201 or email hhw@honolulu.gov. Source: https://www.honolulu.gov/env/ref/hhw-2/ (checked 2027-01-01)'

# Jan 1 2027: re-verified E.J. Gore against https://sbpg.net/171/Public-Works; added Cleveland electronics drop-off
# from the operator's own pages https://www.pcsforpeople.org/locations/cleveland/ and https://www.pcsforpeople.org/faqs/.
J1="2027-01-01"
for m in M:
    for f in m["facilities"]:
        if m["st"]=="LA" and f["name"]=="St. Bernard Parish E.J. Gore Pump Station Dump Site": f["checked"]=J1
add("Cleveland",
  F("PCs for People Cleveland (electronics recycling)","3126 St Clair Ave NE, Cleveland, OH 44114",
    "Mon–Fri 10am–4:30pm; closed Sat–Sun; holiday closure December 24–January 1, reopening January 4",
    "https://www.pcsforpeople.org/locations/cleveland/",
    "Computer-related electronics, including computers and computer accessories of any age or condition. Not accepted: home appliances and light bulbs",
    "PCs for People's e-waste FAQ lists free business and organization recycling for nearly all computer-related electronics; CRT (tube) computer monitors and televisions 55 cents per pound; multifunction copiers 22 cents per pound. Other individual drop-off fees are not stated",
    "Take deliveries to the back delivery door and ring the doorbell. (877) 450-8585. Accepted items: https://www.pcsforpeople.org/faqs/",
    checked=J1))

# Stable facility URLs and reviewed answers live in a separate source-backed seed file.
# A changed listing invalidates old answers instead of silently carrying them forward.
import hashlib, re
from facility_questions import unknown_questions
DETAILS=json.load(open("data/facility_details.json"))
for m in M:
    for f in m["facilities"]:
        key=m["st"]+"|"+m["city"]+"|"+f["name"]
        detail=DETAILS.get(key,{})
        f["slug"]=detail.get("slug") or re.sub(r"[^a-z0-9]+","-",f["name"].lower()).strip("-")
        fingerprint=hashlib.sha256(json.dumps({k:f[k] for k in ["accepts","fees","notes","hours"]},sort_keys=True).encode()).hexdigest()
        fresh=(detail.get("listing_fingerprint")==fingerprint and detail.get("source")==f["source"] and detail.get("source_checked")==f["checked"])
        f["questions"]=detail["questions"] if fresh else unknown_questions()
        f["operator"]=detail.get("operator","not stated by source") if fresh else "not stated by source"
        if fresh:
            f.update(detail.get("source_fields",{}))
            f["source_notice"]=detail.get("source_notice", "")
            f["questions_reviewed"]=detail.get("questions_reviewed",f["checked"])

# 2026-11-29 geocode pass: only official government or operator facts.
# Munford Road: ZIP 23140 is published on CVWMA's drop-off list
# (https://cvwma.com/programs/drop-off-recycling/) and in Charles City County
# newsletters. Census, Nominatim and VGIN did not match house number 15000, and
# the county parcel GIS has no 15000 Munford parcel, so no coordinates are stored.
# Jefferson Parish Landfill: the parish already publishes
# "5800 Highway 90 West, Waggaman, LA 70094". Coordinates are US EPA FRS/ECHO
# SpatialMetadata for registry 110013981557 (NAD83, 30 m, center of facility),
# retrieved 2026-11-29 from
# https://echodata.epa.gov/echo/dfr_rest_services.get_dfr?output=JSON&p_id=110013981557
for m in M:
    for f in m["facilities"]:
        if f["name"]=="Jefferson Parish Landfill (Citizens' Dump Area)":
            f["lat"]=29.91358
            f["lng"]=-90.26118
            f["geocode_source"]="US EPA FRS/ECHO SpatialMetadata, registry 110013981557, NAD83, 30 m, center of facility; https://echo.epa.gov/detailed-facility-report?fid=110013981557"

json.dump(M,open("data/facilities.json","w"),indent=1,ensure_ascii=False)
print(len(M),"metros",sum(len(m["facilities"]) for m in M),"facilities")
