"""Checks every name at the .com registry, writes the names that went into names.json, then builds the site folder.
Run: python3 -I build.py OUTPUT_FOLDER            (needs only Python and internet)
names.json: newest names first. seen = first day online. gone = registration date, written by this script.
g, sub = category and subcategory the name moves into after its day, hidden (both must exist in private.json).
The home page shows no names since 26 Dec 2026: the 5 names of the day go only to the newsletter. names.json stays as the list of the names that were shown.
To bring the names of the day back: they are in the git history, commit "Main button, How it works, niches inside level 2, fewer tweets, Wall hidden".
px = the drawing: c = colors by letter, g = 14 to 16 rows of 8 letters, the left half, mirrored by the page. "." is empty, K the dark outline.
The Wall: hidden on the home page until it has 3 names (its part and the footer link are in the git history, commit "Real examples under each niche"). /wall stays reachable.
private.json: only how many private names wait in each category, never a name."""
import hashlib, json, os, re, runpy, shutil, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, "names.json")
names = json.load(open(path, encoding="utf-8"))
cats = {(c, s) for c, l in json.load(open(os.path.join(here, "private.json"), encoding="utf-8"))["cats"] for s, _ in l}
lost = [n["id"] for n in names if (n.get("g"), n.get("sub")) not in cats]
if lost:
    raise SystemExit(f"No such category for: {lost}")

def registered(name):
    """None if the .com is free, else its registration date."""
    for wait in (1, 3, 6):
        try:
            with urllib.request.urlopen(f"https://rdap.verisign.com/com/v1/domain/{name}.com", timeout=20) as r:
                return next(e["eventDate"] for e in json.load(r)["events"] if e["eventAction"] == "registration")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
        except OSError:
            pass
        time.sleep(wait)
    raise SystemExit(f"No answer from the registry for {name}. Nothing was changed, run it again.")

todo = [n for n in names if not n.get("gone")]
with ThreadPoolExecutor(5) as pool:
    for n, date in zip(todo, pool.map(lambda n: registered(n["id"]), todo)):
        if date:
            n["gone"] = date
            print("GONE", n["id"], "seen", n["seen"], "registered", date)
json.dump(names, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
page = open(os.path.join(here, "src.html"), encoding="utf-8").read()
private = open(os.path.join(here, "private.json"), encoding="utf-8").read()
page = page.replace("/*PRIVATE*/", private)
version = hashlib.sha256(page.encode()).hexdigest()[:12]
page = page.replace("/*VERSION*/", version)
open(os.path.join(out, "version.txt"), "w").write(version)
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
for f in ("ape.webp", "faces.jpg", "share.jpg", "email-logo.png", "404.html", "_headers", "robots.txt", "sitemap.xml", "logo.svg", "header.svg", "mark.svg", "block.svg", "favicon.ico", "site.webmanifest", "icon-48.png", "icon-96.png", "icon-180.png", "icon-192.png", "icon-512.png", "icon-mask-512.png"):
    shutil.copy(os.path.join(here, f), out)

shutil.copytree(os.path.join(here, "fonts"), os.path.join(out, "fonts"), dirs_exist_ok=True)

# THE WALL (usethisname.com/wall). wall.json = one line per taken spot, an ad paid by the owner of the name:
# {"spot": 4, "name": "Name.com", "price": 900, "owner": "x_username", "url": "https://sale page or empty", "since": "2027-01-05", "until": "last day"}
# Spots 1 to 3 are the big ones. An empty list shows 10 empty spots.
wall = json.load(open(os.path.join(here, "wall.json"), encoding="utf-8"))
for w in wall:
    ok = (w["spot"] in range(1, 11) and re.fullmatch(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+", w["name"]) and isinstance(w["price"], int) and w["price"] > 0
          and re.fullmatch(r"\w{1,15}", w["owner"]) and re.match(r"https://[^\s\"<>]+$|$", w.get("url", "")) and all(datetime.strptime(w[d], "%Y-%m-%d") for d in ("since", "until")))
    if not ok:
        raise SystemExit(f"Mistake in wall.json: {w}")
if len({w["spot"] for w in wall}) != len(wall):
    raise SystemExit("Two names on the same spot in wall.json")
os.makedirs(os.path.join(out, "wall"), exist_ok=True)
page = open(os.path.join(here, "wall.html"), encoding="utf-8").read().replace("/*WALL*/", json.dumps(wall, ensure_ascii=False).replace("</", "<\\/"))
open(os.path.join(out, "wall", "index.html"), "w", encoding="utf-8").write(page)

# THANKS (usethisname.com/thanks): PayPal brings the client here after the payment (Auto-return in each payment link)
os.makedirs(os.path.join(out, "thanks"), exist_ok=True)
shutil.copy(os.path.join(here, "thanks.html"), os.path.join(out, "thanks", "index.html"))

# TERMS and PRIVACY (usethisname.com/terms and /privacy), texts in legal.md
runpy.run_path(os.path.join(here, "legal.py"))

# NAMES, DOMAINS, USERNAMES, PRICES, NEWSLETTER, QUESTIONS: the pages Google can show under the home page
runpy.run_path(os.path.join(here, "pages.py"))

# VISIT COUNT, only the owner sees the numbers (cloud.umami.is). /not-me takes a browser out of the count, no page links to it
os.makedirs(os.path.join(out, "not-me"), exist_ok=True)
shutil.copy(os.path.join(here, "not-me.html"), os.path.join(out, "not-me", "index.html"))
UMAMI_ID = "91908657-583e-4a0f-a595-a4be32567b09"  # the website ID given by Umami, it is public. Privacy in legal.md must describe the count
if not re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", UMAMI_ID):
    raise SystemExit("UMAMI_ID is missing in build.py")
count = open(os.path.join(here, "count.html"), encoding="utf-8").read().replace("UMAMI_ID", UMAMI_ID)
for f in ("index.html", "wall/index.html", "terms/index.html", "privacy/index.html", "names/index.html", "domains/index.html", "usernames/index.html", "prices/index.html", "newsletter/index.html", "questions/index.html"):
    f = os.path.join(out, f)
    page = open(f, encoding="utf-8").read()
    if page.count("</head>") != 1:
        raise SystemExit(f"No single </head> in {f}")
    open(f, "w", encoding="utf-8").write(page.replace("</head>", count + "</head>"))
print(len(names), "names,", sum(not n.get("gone") for n in names), "still free")
