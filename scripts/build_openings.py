"""Builds /chicago/new-restaurants/ from City of Chicago business licenses (public data).

Runs weekly in GitHub Actions. Standard library only. If the city API fails, the old page
is left untouched and the job fails (so GitHub emails an alert).
"""
import json, html, re, time, datetime as dt, pathlib, urllib.parse, urllib.request

URL = "https://data.cityofchicago.org/resource/r5kz-chrr.json"
OUT = pathlib.Path(__file__).resolve().parent.parent / "chicago" / "new-restaurants" / "index.html"
DAYS = 28


def get(params):
    full = URL + "?" + urllib.parse.urlencode(params)
    for i in range(6):
        try:
            with urllib.request.urlopen(full, timeout=60) as r:
                return json.load(r)
        except Exception:
            if i == 5:
                raise
            time.sleep(10 * 2 ** i)


NOT_RESTAURANT = re.compile(r"\b(shell|bp|mobil|citgo|marathon|speedway|gas|fuel|convenience|food mart|mini mart|mart|liquors?|pharmacy|walgreens|cvs|7-eleven|dollar|tobacco|smoke|vape|grocery|groceries|supermarket|market)\b", re.I)


def tc(s):
    out = []
    for w in s.split():
        if w[:1].isdigit():
            out.append(w.lower())
        elif w.upper() in ("LLC", "INC", "INC.", "BBQ", "USA"):
            out.append(w.upper().replace("INC", "Inc"))
        else:
            out.append(w[:1].upper() + w[1:].lower())
    return " ".join(out)


def main():
    today = dt.date.today()
    since = today - dt.timedelta(days=DAYS)
    rows = get({
        "$select": "doing_business_as_name,legal_name,address,community_area_name,date_issued,license_description",
        "$where": f"license_code='1006' AND application_type='ISSUE' AND date_issued >= '{since}T00:00:00'",
        "$order": "date_issued DESC", "$limit": 500})
    seen, items = set(), []
    for r in rows:
        name = tc((r.get("doing_business_as_name") or r.get("legal_name") or "").strip())
        addr = tc((r.get("address") or "").strip())
        if not name or (name, addr) in seen or NOT_RESTAURANT.search(name):
            continue
        seen.add((name, addr))
        items.append((r["date_issued"][:10], name, addr, tc(r.get("community_area_name") or "")))
    if not items:
        raise SystemExit("no rows returned; keeping the existing page")
    weeks = {}
    for d, n, a, c in items:
        day = dt.date.fromisoformat(d)
        monday = day - dt.timedelta(days=day.weekday())
        weeks.setdefault(monday, []).append((day, n, a, c))
    e = html.escape
    sections = []
    for monday in sorted(weeks, reverse=True):
        rs = "".join(f"<tr><td>{e(n)}</td><td>{e(a)}</td><td>{e(c)}</td><td>{day:%b %d}</td></tr>"
                     for day, n, a, c in weeks[monday])
        sections.append(f"<h2>Week of {monday:%B %d, %Y} <small>({len(weeks[monday])})</small></h2>"
                        f"<table><tr><th>Business</th><th>Address</th><th>Area</th><th>Licensed</th></tr>{rs}</table>")
    n = len(items)
    page = TEMPLATE.format(n=n, days=DAYS, updated=f"{today:%B %d, %Y}", sections="".join(sections),
                           year=today.year, month=f"{today:%B %Y}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page)
    print(f"wrote {OUT} with {n} businesses")


TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><script async src="https://www.googletagmanager.com/gtag/js?id=AW-18623498732"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18623498732');</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>New Restaurants in Chicago This Week ({month}) · Opening Pipeline</title>
<meta name="description" content="{n} new Chicago restaurants and food businesses licensed in the last {days} days, from City of Chicago records. Updated every week.">
<link rel="canonical" href="https://openingpipeline.com/chicago/new-restaurants/">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0d0e18);--ink:light-dark(#14110f,#e9e8f2);--mut:light-dark(#5d5a66,#a3a1b3);--acc:light-dark(#1d2bd8,#8f98ff);--line:light-dark(#e4e3ea,#262838);--soft:light-dark(#f4f4fb,#161828)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:900px;margin:0 auto;padding:40px max(4vw,16px)}}
h1{{font:600 clamp(28px,4.5vw,42px)/1.15 Spectral,Georgia,serif;margin:0 0 12px}}
h2{{font:600 22px/1.2 Spectral,Georgia,serif;margin:32px 0 8px}}h2 small{{color:var(--mut);font-weight:400}}
.mast{{display:flex;justify-content:space-between;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:28px;font-size:14px;color:var(--mut)}}
.mast b{{color:var(--ink)}}a{{color:var(--acc)}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:6px 8px 6px 0;border-bottom:1px solid var(--line);vertical-align:top}}th{{color:var(--mut);font-weight:600}}
.cta{{border:1px solid var(--line);background:var(--soft);border-radius:12px;padding:16px 18px;margin:20px 0}}
.btn{{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;font-weight:600;padding:10px 16px;border-radius:8px;margin-top:8px}}
footer{{margin-top:40px;padding-top:14px;border-top:1px solid var(--line);font-size:13px;color:var(--mut)}}
</style></head><body><div class="wrap">
<div class="mast"><span><b><a href="/" style="color:inherit;text-decoration:none">Opening Pipeline</a></b> · Chicago</span><span>Updated {updated}</span></div>
<h1>New restaurants in Chicago this week</h1>
<p>{n} restaurants and food businesses received a new City of Chicago retail food license in the last {days} days. Some are brand-new openings, some are new owners or new locations of existing businesses. Updated every Monday from public city records.</p>
<div class="cta"><b>Sell to restaurants?</b> Get this list in your inbox every Monday, free. The full briefing adds build-out permits weeks before opening, the contractors on each job and the top 5 picks.<br>
<a class="btn" href="/start/?utm_source=seo&utm_medium=organic&utm_campaign=chi_new_restaurants">Get the free weekly list</a></div>
{sections}
<div class="cta"><b>Want these before they open?</b> Building permits show new kitchens weeks before the license. <a href="/start/?utm_source=seo&utm_medium=organic&utm_campaign=chi_new_restaurants_bottom">Start the full briefing free for 4 weeks</a>. Or <a href="/report/?utm_source=seo&utm_medium=organic&utm_campaign=chi_new_restaurants_report">get a free growth report for your territory</a>.</div>
<footer>Source: City of Chicago Data Portal, business licenses (retail food establishments, new issues). Listing a business does not mean it is open yet or that any service contract is available. Opening Pipeline, 6547 N Academy Blvd #1240, Colorado Springs, CO 80918. <a href="mailto:hello@openingpipeline.com">hello@openingpipeline.com</a></footer>
</div></body></html>
"""

if __name__ == "__main__":
    main()
"""Builds /chicago/new-restaurants/ from City of Chicago business licenses (public data).

Runs weekly in GitHub Actions. Standard library only. If the city API fails, the old page
is left untouched and the job fails (so GitHub emails an alert).
"""
import json, html, re, time, datetime as dt, pathlib, urllib.parse, urllib.request

URL = "https://data.cityofchicago.org/resource/r5kz-chrr.json"
OUT = pathlib.Path(__file__).resolve().parent.parent / "chicago" / "new-restaurants" / "index.html"
DAYS = 28


def get(params):
    full = URL + "?" + urllib.parse.urlencode(params)
    for i in range(6):
        try:
            with urllib.request.urlopen(full, timeout=60) as r:
                return json.load(r)
        except Exception:
            if i == 5:
                raise
            time.sleep(10 * 2 ** i)


NOT_RESTAURANT = re.compile(r"\b(shell|bp|mobil|citgo|marathon|speedway|gas|fuel|convenience|food mart|mini mart|mart|liquors?|pharmacy|walgreens|cvs|7-eleven|dollar|tobacco|smoke|vape|grocery|groceries|supermarket|market)\b", re.I)


def tc(s):
    out = []
    for w in s.split():
        if w[:1].isdigit():
            out.append(w.lower())
        elif w.upper() in ("LLC", "INC", "INC.", "BBQ", "USA"):
            out.append(w.upper().replace("INC", "Inc"))
        else:
            out.append(w[:1].upper() + w[1:].lower())
    return " ".join(out)


def main():
    today = dt.date.today()
    since = today - dt.timedelta(days=DAYS)
    rows = get({
        "$select": "doing_business_as_name,legal_name,address,community_area_name,date_issued,license_description",
        "$where": f"license_code='1006' AND application_type='ISSUE' AND date_issued >= '{since}T00:00:00'",
        "$order": "date_issued DESC", "$limit": 500})
    seen, items = set(), []
    for r in rows:
        name = tc((r.get("doing_business_as_name") or r.get("legal_name") or "").strip())
        addr = tc((r.get("address") or "").strip())
        if not name or (name, addr) in seen or NOT_RESTAURANT.search(name):
            continue
        seen.add((name, addr))
        items.append((r["date_issued"][:10], name, addr, tc(r.get("community_area_name") or "")))
    if not items:
        raise SystemExit("no rows returned; keeping the existing page")
    weeks = {}
    for d, n, a, c in items:
        day = dt.date.fromisoformat(d)
        monday = day - dt.timedelta(days=day.weekday())
        weeks.setdefault(monday, []).append((day, n, a, c))
    e = html.escape
    sections = []
    for monday in sorted(weeks, reverse=True):
        rs = "".join(f"<tr><td>{e(n)}</td><td>{e(a)}</td><td>{e(c)}</td><td>{day:%b %d}</td></tr>"
                     for day, n, a, c in weeks[monday])
        sections.append(f"<h2>Week of {monday:%B %d, %Y} <small>({len(weeks[monday])})</small></h2>"
                        f"<table><tr><th>Business</th><th>Address</th><th>Area</th><th>Licensed</th></tr>{rs}</table>")
    n = len(items)
    page = TEMPLATE.format(n=n, days=DAYS, updated=f"{today:%B %d, %Y}", sections="".join(sections),
                           year=today.year, month=f"{today:%B %Y}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page)
    print(f"wrote {OUT} with {n} businesses")


TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><script async src="https://www.googletagmanager.com/gtag/js?id=AW-18623498732"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18623498732');</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>New Restaurants in Chicago This Week ({month}) · Opening Pipeline</title>
<meta name="description" content="{n} new Chicago restaurants and food businesses licensed in the last {days} days, from City of Chicago records. Updated every week.">
<link rel="canonical" href="https://openingpipeline.com/chicago/new-restaurants/">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0d0e18);--ink:light-dark(#14110f,#e9e8f2);--mut:light-dark(#5d5a66,#a3a1b3);--acc:light-dark(#1d2bd8,#8f98ff);--line:light-dark(#e4e3ea,#262838);--soft:light-dark(#f4f4fb,#161828)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:900px;margin:0 auto;padding:40px max(4vw,16px)}}
h1{{font:600 clamp(28px,4.5vw,42px)/1.15 Spectral,Georgia,serif;margin:0 0 12px}}
h2{{font:600 22px/1.2 Spectral,Georgia,serif;margin:32px 0 8px}}h2 small{{color:var(--mut);font-weight:400}}
.mast{{display:flex;justify-content:space-between;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:28px;font-size:14px;color:var(--mut)}}
.mast b{{color:var(--ink)}}a{{color:var(--acc)}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:6px 8px 6px 0;border-bottom:1px solid var(--line);vertical-align:top}}th{{color:var(--mut);font-weight:600}}
.cta{{border:1px solid var(--line);background:var(--soft);border-radius:12px;padding:16px 18px;margin:20px 0}}
.btn{{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;font-weight:600;padding:10px 16px;border-radius:8px;margin-top:8px}}
footer{{margin-top:40px;padding-top:14px;border-top:1px solid var(--line);font-size:13px;color:var(--mut)}}
</style></head><body><div class="wrap">
<div class="mast"><span><b><a href="/" style="color:inherit;text-decoration:none">Opening Pipeline</a></b> · Chicago</span><span>Updated {updated}</span></div>
<h1>New restaurants in Chicago this week</h1>
<p>{n} restaurants and food businesses received a new City of Chicago retail food license in the last {days} days. Some are brand-new openings, some are new owners or new locations of existing businesses. Updated every Monday from public city records.</p>
<div class="cta"><b>Sell to restaurants?</b> Get this list in your inbox every Monday, free. The full briefing adds build-out permits weeks before opening, the contractors on each job and the top 5 picks.<br>
<a class="btn" href="/start/?utm_source=seo&utm_medium=organic&utm_campaign=chi_new_restaurants">Get the free weekly list</a></div>
{sections}
<div class="cta"><b>Want these before they open?</b> Building permits show new kitchens weeks before the license. <a href="/start/?utm_source=seo&utm_medium=organic&utm_campaign=chi_new_restaurants_bottom">Start the full briefing free for 4 weeks</a>.</div>
<footer>Source: City of Chicago Data Portal, business licenses (retail food establishments, new issues). Listing a business does not mean it is open yet or that any service contract is available. Opening Pipeline, 6547 N Academy Blvd #1240, Colorado Springs, CO 80918. <a href="mailto:hello@openingpipeline.com">hello@openingpipeline.com</a></footer>
</div></body></html>
"""

if __name__ == "__main__":
    main()
