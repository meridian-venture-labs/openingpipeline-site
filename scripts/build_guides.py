"""Builds the 4 buyer-focused guide pages for openingpipeline.com from figures pulled from the
City of Chicago Data Portal. Run locally; output goes to ../chicago/<slug>/index.html.
Refresh: re-pull the FACTS numbers (queries in the comments) and re-run.
"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AS_OF = "December 8, 2026"
# Queries (Socrata, data.cityofchicago.org):
#  licenses r5kz-chrr: license_code='1006' AND application_type='ISSUE', by month Dec 2025-Nov 2026
#  active: license_code='1006' AND license_status='AAI' AND expiration_date>now, count(distinct license_id)
#  inspections 4ijn-s7e5: facility_type='Restaurant' AND inspection_date>='2025-12-01'
#  permits ydr8-5enu: permit_type in (RENOVATION/ALTERATION, NEW CONSTRUCTION) AND work_description like '%RESTAURANT%'
F = dict(
    lic12=1015, lic_month_lo=62, lic_month_hi=104, lic_avg=85,
    active=11318,
    insp=11897, fail=2109, pest=1778, pest_fail=1043, hood=941, grease=261,
    lic_insp=1524, lic_fail=280, lic_notready=327,
    permits12=229,
    areas=[("Near West Side", 64), ("Near North Side", 64), ("Loop", 60), ("West Town", 57), ("Lake View", 52),
           ("Lincoln Park", 40), ("Logan Square", 40), ("Austin", 38), ("West Ridge", 27), ("Humboldt Park", 25)],
)
SRC = ("Sources: City of Chicago Data Portal: Business Licenses (retail food establishment licenses newly issued, "
       "Dec 1, 2025 to Nov 30, 2026), Food Inspections (restaurant inspections Dec 1, 2025 to " + AS_OF + ") and "
       "Building Permits (renovation and new construction permits whose description mentions a restaurant, same 12 months). "
       "Figures pulled " + AS_OF + ".")


def pct(a, b):
    return f"{round(100 * a / b)}%"


def areas_table():
    rows = "".join(f"<tr><td>{a}</td><td>{n}</td></tr>" for a, n in F["areas"])
    return f"<table><tr><th>Community area</th><th>New retail food licenses, last 12 months</th></tr>{rows}</table>"


def facts_common():
    return f"""<ul>
<li><b>{F['lic12']:,} new retail food establishment licenses</b> were issued in Chicago in the last 12 months, between {F['lic_month_lo']} and {F['lic_month_hi']} a month (about {F['lic_avg']} on average). This license type covers restaurants, cafes, bakeries and also some grocery and convenience stores. Some are brand-new businesses, others are new owners or new locations.</li>
<li><b>{F['active']:,} retail food establishment licenses</b> are active in the city today.</li>
<li><b>{F['permits12']} renovation or new-construction building permits</b> in the same 12 months mention a restaurant in the work description. Permits usually come weeks or months before the business opens.</li>
</ul>"""


def cta(trade, label="Build my free Growth Report"):
    return (f'<div class="cta"><b>See the numbers for your own territory.</b> The free Growth Report shows the new restaurant kitchens '
            f'in your part of Chicago over the last 90 days, the newest ones by name, and a 30-day plan with call and email templates for your trade.'
            f'<br><a class="btn" href="/report/?utm_source=guide&amp;utm_medium=organic&amp;utm_campaign={trade}">{label}</a> '
            f'<a href="/start/?utm_source=guide&amp;utm_medium=organic&amp;utm_campaign={trade}">or get the free weekly list</a></div>')


PAGES = []

PAGES.append(dict(
    slug="commercial-kitchen-cleaning-contracts", trade="hood",
    title="How to Get More Commercial Kitchen Cleaning Contracts in Chicago",
    desc="A practical guide for Chicago kitchen exhaust and hood cleaning companies: how many new restaurant kitchens open each year, NFPA 96 cleaning frequencies, when to reach new owners, and scripts that win recurring contracts.",
    h1="How to get more commercial kitchen cleaning contracts in Chicago",
    lede="Most hood cleaning companies grow by word of mouth and by taking accounts from competitors. The steadier source is new kitchens: every new restaurant needs an exhaust cleaning vendor, and most have not chosen one when they open. Here is what the city's own records show and how to turn them into recurring contracts.",
    body=lambda: f"""
<h2>The numbers (City of Chicago records)</h2>
{facts_common()}
<ul><li>In {F['insp']:,} restaurant health inspections since December 1, 2025, <b>{F['hood']:,} inspection reports mention the hood</b> in a cited violation, typically dirty or greasy hood filters, grease build-up or hood lights out. Health inspectors do not certify exhaust cleaning (that is the fire code), but these citations show which kitchens are falling behind.</li></ul>
<h3>Where new kitchens are opening</h3>{areas_table()}

<h2>Why new kitchens are the best hood cleaning leads</h2>
<p><b>Fact:</b> NFPA 96, the fire code standard for commercial kitchen ventilation, sets inspection and cleaning frequencies by cooking volume: monthly for solid-fuel cooking, quarterly for high-volume operations such as 24-hour cooking, charbroiling or wok cooking, every six months for moderate-volume cooking, and yearly for low-volume operations. Check the edition your local fire authority enforces.</p>
<p><b>What that means for you (estimate):</b> a typical full-service or quick-service restaurant is a 2 to 4 times a year account. At a few hundred dollars per cleaning, one new account is worth roughly $800 to $2,000 a year, every year, before add-ons like fan belts, filter exchange or access panels. Use your own prices.</p>
<p>A new restaurant has no cleaning history and often no vendor yet. The owner is also juggling dozens of decisions before opening, so the company that shows up early with a simple schedule and the paperwork the fire inspector will ask for usually wins.</p>

<h2>A 4-step playbook</h2>
<ol>
<li><b>Watch permits, not just openings.</b> Renovation and new-construction permits name the ventilation contractor installing the hood. That is your earliest signal, often weeks before the license.</li>
<li><b>Partner with the installers.</b> Ventilation and HVAC contractors install hoods but rarely clean them. Offer a simple referral thank-you for every introduction that becomes a customer.</li>
<li><b>Reach the owner 2 to 6 weeks before opening.</b> Offer the first cleaning on the schedule NFPA 96 calls for, plus the service sticker and report the fire inspector expects.</li>
<li><b>Lock in the schedule.</b> Put the next 4 cleanings on the calendar at the first visit. Recurring work is the whole point.</li>
</ol>

<h2>Script you can use today</h2>
<div class="tpl">Hi, I'm [name] with [company]. I saw you're opening at [address]. We set up hood cleaning schedules for new kitchens so the fire inspection and insurance paperwork are covered from day one. Who handles vendors for the kitchen? Could I come by for 10 minutes before you open?</div>
<p>The free Growth Report gives you the full set: walk-in script, door-hanger text, follow-up email and contractor referral note, written for your trade.</p>
{cta('hood')}

<h2>Questions</h2>
<h3>How often do restaurants need hood cleaning?</h3><p>Under NFPA 96: monthly for solid fuel, quarterly for high volume, semiannually for moderate volume, annually for low volume. The local fire authority decides which edition applies.</p>
<h3>Where do I find new restaurants before they open?</h3><p>City building permits and business licenses are public. Opening Pipeline reads both every day and sends the new Chicago kitchens every Monday, free.</p>
"""))

PAGES.append(dict(
    slug="restaurant-pest-control-customers", trade="pest",
    title="How to Find New Restaurant Pest Control Customers in Chicago",
    desc="Chicago health inspection data shows how often pests come up in restaurant inspections. How pest control companies can find new restaurants early and win monthly service contracts.",
    h1="How to find new restaurant pest control customers in Chicago",
    lede="Restaurants are some of the best commercial pest control accounts: monthly service, strict inspections and owners who cannot afford a failed one. Chicago's public health inspection records show how big the need is, and its license and permit records show where new accounts are opening.",
    body=lambda: f"""
<h2>The numbers (City of Chicago records)</h2>
<ul>
<li>The Chicago Department of Public Health ran <b>{F['insp']:,} restaurant inspections</b> between December 1, 2025 and {AS_OF}. <b>{F['fail']:,} failed</b>.</li>
<li><b>{F['pest']:,} of those inspections ({pct(F['pest'], F['insp'])}) cited the violation "Insects, rodents and animals not present"</b>, which inspectors record when they find pest activity or conditions that invite it.</li>
<li>Of the {F['fail']:,} failed restaurant inspections, <b>{F['pest_fail']:,} ({pct(F['pest_fail'], F['fail'])}) included that pest violation.</b></li>
<li>New food businesses are inspected before they get their license: <b>{F['lic_insp']:,} restaurant license inspections</b> in the same period, of which {F['lic_fail']} failed and {F['lic_notready']} were marked not ready.</li>
</ul>
{facts_common()}
<h3>Where new food businesses are opening</h3>{areas_table()}

<h2>What that means for you</h2>
<p><b>Fact:</b> about half of failed restaurant inspections in Chicago include a pest violation, and new restaurants are inspected before they can open.</p>
<p><b>Estimate:</b> commercial restaurant pest programs commonly run on monthly visits. At $100 to $250 a month, one restaurant is worth roughly $1,200 to $3,000 a year in recurring revenue. A new restaurant also often needs an initial treatment, because construction disturbs pests. Use your own prices.</p>

<h2>A 4-step playbook</h2>
<ol>
<li><b>Start before the license inspection.</b> Build-out permits and new license applications show up before opening. A documented pest program is one less thing for the owner to worry about at inspection.</li>
<li><b>Lead with the inspection, not the bugs.</b> Owners respond to "pass your health inspection" more than to "pest control". Offer service logs and a device map the inspector can see.</li>
<li><b>Offer an opening treatment.</b> A one-time post-construction treatment is an easy yes and starts the relationship.</li>
<li><b>Convert to monthly.</b> Book the recurring schedule at the first visit.</li>
</ol>

<h2>Script you can use today</h2>
<div class="tpl">Hi, I'm [name] with [company]. Congratulations on the new restaurant at [address]. We help new kitchens have a documented pest program in place before their health inspection, starting with a post-construction treatment. Who should I talk to about it?</div>
{cta('pest')}

<h2>Questions</h2>
<h3>How can I see a restaurant's inspection history?</h3><p>Chicago publishes every food inspection on its Data Portal (Food Inspections dataset), including the violations cited.</p>
<h3>How do I find restaurants before they open?</h3><p>Building permits and new business licenses are public records. Opening Pipeline reads them daily and sends the new Chicago kitchens every Monday, free.</p>
"""))

PAGES.append(dict(
    slug="new-restaurant-sales-leads", trade="leads",
    title="New Restaurant Sales Leads in Chicago: Where to Find Them and How to Win Them",
    desc="Where new restaurant sales leads in Chicago come from (building permits, business licenses, inspections), how many there are, and how service and supply companies turn them into recurring accounts.",
    h1="New restaurant sales leads in Chicago",
    lede="If you sell a service or supply to restaurants, a new opening is the moment the owner picks vendors. Chicago publishes three records that show new restaurants coming: building permits, business licenses and health inspections. Here is what each one tells you, how many there are, and how to use them.",
    body=lambda: f"""
<h2>The numbers (City of Chicago records)</h2>
{facts_common()}
<ul><li><b>{F['lic_insp']:,} restaurant license inspections</b> were done by the health department in the same period. Every one is a food business trying to open.</li></ul>
<h3>Where they are</h3>{areas_table()}

<h2>The three signals, from earliest to latest</h2>
<table><tr><th>Signal</th><th>What it tells you</th><th>Typical timing</th></tr>
<tr><td>Building permit (renovation or new construction)</td><td>A space is being built out as a restaurant. Names the general, ventilation, refrigeration and plumbing contractors.</td><td>Weeks to months before opening</td></tr>
<tr><td>Business license issued</td><td>The business name, owner of record and address. Some are new owners of an existing restaurant.</td><td>Around opening</td></tr>
<tr><td>Health inspection (license type)</td><td>The business is being inspected to open.</td><td>Days to weeks before opening</td></tr></table>
<p>Timing estimates are ours and vary widely by project.</p>

<h2>Who should chase which signal</h2>
<ul>
<li><b>Kitchen equipment, refrigeration, hood installation:</b> permits. By the time the license is issued, equipment is bought. See <a href="/chicago/commercial-kitchen-cleaning-contracts/">hood cleaning</a>.</li>
<li><b>Hood cleaning, grease trap service, pest control:</b> permits and new licenses. The owner picks these recurring vendors right before and after opening. See <a href="/chicago/restaurant-pest-control-customers/">pest control</a> and <a href="/chicago/grease-trap-cleaning-business/">grease trap</a>.</li>
<li><b>Linen, uniforms, POS, food and beverage supply:</b> new licenses, including ownership changes.</li>
</ul>

<h2>How to work new restaurant leads</h2>
<ol>
<li><b>Same week, every week.</b> Check new permits and licenses every Monday. Speed matters more than volume.</li>
<li><b>Walk in during the afternoon lull</b> (2 to 4 PM) or call. Ask who handles vendors.</li>
<li><b>Use the contractors.</b> The contractors on a permit know the owner and the opening date.</li>
<li><b>Follow up once by email</b> with one clear offer and a date.</li>
</ol>
{cta('leads')}
<p>Prefer a list? <a href="/chicago/new-restaurants/">See the new Chicago restaurants from the last 28 days</a>, updated every Monday.</p>

<h2>Questions</h2>
<h3>Are these leads exclusive?</h3><p>No. Permits and licenses are public records, so the advantage is speed and how well you follow up.</p>
<h3>Does a new license mean a brand-new restaurant?</h3><p>Not always. Some are new owners or new locations of existing businesses. Both can be good leads, because a new owner often changes vendors.</p>
"""))

PAGES.append(dict(
    slug="grease-trap-cleaning-business", trade="grease",
    title="How to Grow a Commercial Grease Trap Cleaning Business in Chicago",
    desc="How Chicago grease trap and interceptor service companies can find new restaurant accounts, using city permit, license and inspection data, plus a simple playbook to win recurring pumping contracts.",
    h1="How to grow a commercial grease trap cleaning business in Chicago",
    lede="Grease trap and interceptor pumping is recurring by nature, so growth comes down to adding accounts. New restaurants are the cleanest opportunity: the trap is new, there is no service history and the owner has not picked a vendor. Here is where to find them in Chicago and how to win them.",
    body=lambda: f"""
<h2>The numbers (City of Chicago records)</h2>
{facts_common()}
<ul><li>Since December 1, 2025, <b>{F['grease']} restaurant health inspection reports mention a grease trap</b> in a cited violation, such as leaks or grease build-up around the trap. That is a small share of all inspections, but every one is a kitchen with a visible problem.</li></ul>
<h3>Where new kitchens are opening</h3>{areas_table()}

<h2>What that means for you</h2>
<p><b>Fact:</b> about {F['lic_avg']} new retail food licenses a month in Chicago, and around {round(F['permits12'] / 12)} restaurant build-out or renovation permits a month.</p>
<p><b>Estimate:</b> many restaurant grease traps are pumped every 1 to 3 months. A common industry rule of thumb is to pump before fats, oils, grease and solids reach about a quarter of the trap's capacity. At $150 to $400 a visit, one account is worth roughly $600 to $2,400 a year. Larger in-ground interceptors are serviced less often but at a higher price. Use your own numbers.</p>

<h2>A 4-step playbook</h2>
<ol>
<li><b>Find kitchens that cook.</b> Not every food license has a grease trap. Focus on restaurants with fryers, grills and dishwashing.</li>
<li><b>Use the plumbers.</b> Build-out permits name the plumbing contractor who installs the trap or interceptor. They are a natural referral partner.</li>
<li><b>Offer the first pump-out free or discounted</b> with a written schedule and service log, so the owner has records if the city or the landlord asks.</li>
<li><b>Bundle.</b> Many owners would rather have one vendor for grease trap service and line jetting.</li>
</ol>

<h2>Script you can use today</h2>
<div class="tpl">Hi, I'm [name] with [company]. I saw you're opening at [address]. We set up grease trap pumping schedules for new kitchens so there are no backups or surprise bills in the first busy months. Who handles vendors for the kitchen?</div>
{cta('grease')}

<h2>Questions</h2>
<h3>How often should a restaurant grease trap be pumped?</h3><p>It depends on trap size and cooking volume. Many are pumped every 1 to 3 months; follow the local code and the manufacturer's guidance.</p>
<h3>How do I find new restaurants before they open?</h3><p>City building permits and new business licenses are public. Opening Pipeline reads them every day and sends the new Chicago kitchens every Monday, free.</p>
"""))

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><script async src="https://www.googletagmanager.com/gtag/js?id=AW-18623498732"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18623498732');</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Opening Pipeline</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://openingpipeline.com/chicago/{slug}/">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0d0e18);--ink:light-dark(#14110f,#e9e8f2);--mut:light-dark(#5d5a66,#a3a1b3);--acc:light-dark(#1d2bd8,#8f98ff);--line:light-dark(#e4e3ea,#262838);--soft:light-dark(#f4f4fb,#161828)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif}}
.wrap{{max-width:820px;margin:0 auto;padding:40px max(5vw,18px)}}
h1{{font:600 clamp(30px,4.8vw,44px)/1.12 Spectral,Georgia,serif;margin:0 0 14px;text-wrap:balance}}
h2{{font:600 25px/1.2 Spectral,Georgia,serif;margin:38px 0 10px}}h3{{font-size:17px;margin:20px 0 6px}}
.mast{{display:flex;justify-content:space-between;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:28px;font-size:14px;color:var(--mut)}}
.mast b{{color:var(--ink)}}a{{color:var(--acc)}}.lede{{font-size:19px}}
table{{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0}}th,td{{text-align:left;padding:6px 10px 6px 0;border-bottom:1px solid var(--line);vertical-align:top}}th{{color:var(--mut);font-weight:600}}
li{{margin:6px 0}}
.tpl{{white-space:pre-wrap;font:15px/1.5 ui-monospace,Menlo,monospace;background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:12px}}
.cta{{border:1px solid var(--line);background:var(--soft);border-radius:12px;padding:16px 18px;margin:24px 0}}
.btn{{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;font-weight:600;padding:10px 16px;border-radius:8px;margin:10px 12px 0 0}}
.src{{font-size:13px;color:var(--mut)}}
footer{{margin-top:40px;padding-top:14px;border-top:1px solid var(--line);font-size:13px;color:var(--mut)}}
</style></head><body><div class="wrap">
<div class="mast"><span><b><a href="/" style="color:inherit;text-decoration:none">Opening Pipeline</a></b> · Chicago</span><span>Guides · data as of {as_of}</span></div>
<h1>{h1}</h1>
<p class="lede">{lede}</p>
{cta_top}
{body}
<p class="src">{src} "Fact" means a figure or rule from a named source. "Estimate" means our assumption; replace it with your own numbers. A new license or permit does not mean a business is open or that a contract is available.</p>
<p>More guides: {more}</p>
<footer>Opening Pipeline, 6547 N Academy Blvd #1240, Colorado Springs, CO 80918. <a href="mailto:hello@openingpipeline.com">hello@openingpipeline.com</a></footer>
</div></body></html>
"""


def main():
    for p in PAGES:
        more = " · ".join(f'<a href="/chicago/{q["slug"]}/">{html.escape(q["h1"][0].upper() + q["h1"][1:])}</a>'
                          for q in PAGES if q is not p)
        out = ROOT / "chicago" / p["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEMPLATE.format(title=html.escape(p["title"]), desc=html.escape(p["desc"]), slug=p["slug"],
                                       as_of=AS_OF, h1=p["h1"], lede=p["lede"], body=p["body"](), src=SRC, more=more,
                                       cta_top=cta(p["trade"], "Get my free Growth Report")))
        print("wrote", out)


if __name__ == "__main__":
    main()
