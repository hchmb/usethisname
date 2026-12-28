"""Builds the 5 pages that Google can show under usethisname.com: domains/, usernames/, prices/, newsletter/ and questions/.
Run by build.py, or alone: python3 -I pages.py OUTPUT_FOLDER      (the folder of the site, it already has fonts/, block.svg and the icons)
Prices and Questions are read from src.html, so a price or an answer is changed in one place only.
The words of Domains and Usernames follow what people type in Google (its suggestions, December 2026).
Titles stay under 38 characters: one line on Google, on phones too. No price in a title. Refunds are not on these pages: order box and Terms only."""
import html, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
src = open(os.path.join(here, "src.html"), encoding="utf-8").read()
X = "https://x.com/itsdomainer"
KIT = re.search(r"KIT='(\d+)'", src).group(1)
APPS = {n: re.search(rf"[{{,]{n}:'(<svg.*?</svg>)'", src).group(1) for n in ("X", "Instagram", "TikTok", "YouTube")}
LINKS = ("Domains", "Usernames", "Prices", "Newsletter", "Questions")

CSS = """@font-face{font-family:"Hanken Grotesk";font-weight:400 800;font-display:swap;src:url(../fonts/hanken.woff2) format("woff2")}@font-face{font-family:"Outfit";size-adjust:79%;font-display:swap;src:url(../fonts/outfit.woff2) format("woff2")}
:root{color-scheme:dark;--gold:#FF7F66;--soft:#DCEBE2;--ln:#2A5E4B;--px:"Outfit",sans-serif}*{box-sizing:border-box}
body{margin:0;background:#0A2B21;color:#FFF1DC;font:400 17px/1.45 "Hanken Grotesk",sans-serif}p,h1,h2{margin:0}a{color:var(--gold);text-underline-offset:3px}:focus-visible{outline:2px solid #fff;outline-offset:2px}
.in{padding-inline:max(16px,calc(50vw - 560px))}
.top{position:sticky;top:0;z-index:2;display:flex;align-items:center;justify-content:space-between;height:64px;background:#0E3B2E}.top img{display:block;width:auto;height:30.24px}.top a:first-child{text-decoration:none}
.top .sm{display:flex;align-items:center;height:30px;padding:0 8px 2px;border:1.5px solid var(--gold);border-radius:12px;font:400 17px/1 var(--px);text-decoration:none;white-space:nowrap}.top .sm:hover{background:var(--gold);color:#0A2B21}
.head{background:#0E3B2E;padding-block:22px 28px}h1{font:400 clamp(30px,9vw,54px)/1.04 var(--px);color:var(--gold);text-wrap:balance}.head p{margin-top:12px;color:var(--soft)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;padding:0;list-style:none}.chips li{display:flex;align-items:center;gap:7px;height:36px;padding:0 12px;border:1.5px solid #3C7D66;border-radius:12px;font:700 15px/1 "Hanken Grotesk",sans-serif}.chips svg{width:16px;height:16px;fill:currentColor}.chips .x{font:400 19px/1 var(--px);padding-bottom:2px}.chips i{font-style:normal;color:var(--gold)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;margin-top:20px;padding:5px 20px 7px;border:0;border-radius:12px;background:#FFF1DC;color:#0A2B21;font:400 25px/1 var(--px);text-decoration:none;cursor:pointer}.btn:hover{background:var(--gold)}
main{padding-block:8px 30px}section{padding-block:18px;border-bottom:1.5px solid var(--ln)}section:last-of-type{border:0}h2{margin-bottom:6px;font:400 23px/1.15 var(--px)}section p,section li{color:var(--soft)}section b{color:#FFF1DC}
section ul{margin:0;padding:0;list-style:none}section li{position:relative;padding-left:18px}section li::before{content:"";position:absolute;left:0;top:.55em;width:8px;height:8px;border-radius:3px;background:var(--gold)}
.lvl h2{display:flex;align-items:center;gap:11px;white-space:nowrap}.lvl h2 i{flex:none;display:grid;place-items:center;width:32px;height:36px;border-radius:9px;background:var(--b);color:var(--f);font-style:normal}.lvl h2 strong{margin-left:auto;font-weight:400;color:var(--gold)}
.end{padding-top:14px}.end p{color:var(--soft)}
form label{display:block;margin-top:18px;font-weight:700}form input{display:block;width:min(100%,340px);height:46px;margin-top:8px;padding:0 14px;border:1.5px solid #3C7D66;border-radius:12px;background:#0A2B21;color:#FFF1DC;font:400 17px/1 "Hanken Grotesk",sans-serif}form input::placeholder{color:#9DBDAE;opacity:1}form input[aria-invalid]{border-color:var(--gold)}form .btn{width:min(100%,340px);margin-top:10px}.head form p{font-size:14px;margin-top:8px}.head form .bad{color:#FF9C88}.ok b{display:block;font:400 22px/1.3 var(--px)}.ok span{display:block}
@media(min-width:900px){.head{padding-block:40px 44px}.head p,section p,section li{font-size:19px}.head form p{font-size:15px}section{display:grid;grid-template-columns:460px 1fr;padding-block:26px}h2{font-size:28px;margin:0}.lvl h2{padding-right:70px;align-self:start}}
footer{border-top:2px solid #3C7D66;padding-block:20px 26px;display:flex;flex-wrap:wrap;gap:12px 26px;font-size:15px}footer a{color:var(--soft);text-decoration:none}footer a:hover{color:var(--gold)}footer [aria-current]{color:#FFF1DC;font-weight:700}
@media(max-width:479px){footer{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between}.chips{gap:6px}.chips li{gap:5px;padding:0 9px;font-size:13px}.chips svg{width:14px;height:14px}}
@media(max-width:350px){body{font-size:15px}.lvl h2{font-size:19px;gap:8px}}"""

esc = lambda t: html.escape(t, quote=False)
def rows(l):
    return "".join(f"<section><h2>{esc(t)}</h2><p>{'<br>'.join(b)}</p></section>\n" for t, b in l)
chips = lambda l: '<ul class="chips">' + "".join(l) + "</ul>"
START = '<a class="btn" href="../#levels">Start from $9</a>'
def end(line, to, word):
    return f'<div class="end"><p>{line}<br><a href="../{to}/">{word}</a></p>{START}</div>'

domains = rows([
    ("Find available domain names", ["Tell me your idea in one message.", "I hunt through 100 names.", "The best 5 reach you, all available.", "Made for your idea, from level 3."]),
    ("Is your domain name taken?", ["The owner can ask any price.", "A longer copy of it is easy to forget.", "I find a better one, still available."]),
    ("How to find one that isn't taken", ["Put two short words together.", "Say it out loud: can people spell it?", "No website does not mean available.", "Only the registry knows."]),
    ("Which extension to choose?", ["<b>.com</b> for any business.", "<b>.ai</b> for an AI product.", "<b>.io</b> for an app or a tool.", "<b>.eth</b> for a crypto identity.", "<b>.si</b> for super intelligence."]),
    ("What does a domain name cost?", ["A .com costs about $12 a year.", "A .ai costs about $165 for 2 years.", "You buy it yourself, so it is 100% yours."]),
]) + end("Do you need the username too?", "usernames", "Find an available username")

usernames = rows([
    ("Is your username taken?", ["Numbers at the end look like a copy.", "So do extra dots and underscores.", "I find you a clean one, still available."]),
    ("One username for all your apps", ["People look for one name everywhere.", "I check X, Instagram, TikTok, YouTube.", "Level 4: names available on all 4."]),
    ("How to choose a good username", ["Easy to say, easy to type.", "15 characters or less: the limit on X.", "No year in it, it gets old fast."]),
    ("Not taken, but unavailable?", ["You see no profile, the app still says no.", "A closed account can keep its username.", "The answer comes when you register it."]),
    ("How it works", ["Tell me your idea in one message.", "I find the usernames and check them.", "You get 5 names in 72 hours or less.", "Take yours fast, it can go at any time."]),
]) + end("Do you need the domain too?", "domains", "Find a domain name for your business")

# the 5 levels, as they are on the home page
prices, n = "", 0
for style, num, name, sub, price, lines in re.findall(r'<details name="lv"[^>]*style="([^"]+)"><summary><i>(\d)</i><div><h3>(.*?)</h3><span>(.*?)</span></div><strong>(.*?)</strong>.*?</summary><ul>(.*?)</ul>', src, re.S):
    sub = re.sub(r"<[^>]+>", "", sub)
    items = [l for l in re.findall(r"<li>(.*?)</li>", lines) if "fall in love" not in l]
    prices += f'<section class="lvl" style="{style}"><h2><i>{num}</i>{name}<strong>{price}</strong></h2><div><p><b>{sub}</b></p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></div></section>\n'
    n += 1
if n != 5:
    raise SystemExit(f"pages.py read {n} levels in src.html, not 5")
prices += '<div class="end"><p>The domain purchase is not included.<br><a href="../questions/">Your questions</a></p>' + START.replace("Start from $9", "Pick my level") + "</div>"

faq = [(q, a) for q, a in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", src, re.S) if "refund" not in q.lower()]
if len(faq) < 8 or "refund" in str(faq).lower():
    raise SystemExit("pages.py: check the questions in src.html")
questions = "".join(f"<section><h2>{q}</h2><p>{a}</p></section>\n" for q, a in faq) + f'<div class="end"><p>More questions?<br><a href="{X}" target="_blank" rel="noopener">Ask me on X</a></p>{START}</div>'

newsletter = rows([
    ("5 names a day", ["Each one with a brand idea.", "Every .com is available that day.", "Everyone gets the same 5 names.", "First come, first served."]),
    ("Top domain sales", ["The biggest sales, with their price.", "See what a good name is worth."]),
    ("Domain news and tips", ["What changed in domains, in short.", "One tip to find better names."]),
]) + end("Want names for you only?", "prices", "See the 5 levels").replace(START, "")
FORM = f"""<form id="nl" method="post" action="https://app.kit.com/forms/{KIT}/subscriptions"><label for="nle">Your email</label><input id="nle" name="email_address" type="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="254" placeholder="you@email.com" required><button class="btn" type="submit">Get the newsletter</button><p id="nlm" role="status">Unsubscribe in one click, anytime.</p></form>"""
# the same answers as level 1 on the home page (KIT in src.html)
JS = """<script>{const f=document.getElementById('nl'),i=document.getElementById('nle'),m=document.getElementById('nlm'),b=f.querySelector('button');let busy=false;f.noValidate=true;const say=(t,bad)=>{m.textContent=t;m.classList.toggle('bad',!!bad)},done=h=>{f.innerHTML=h;f.firstChild.focus({preventScroll:true})};i.oninput=()=>i.removeAttribute('aria-invalid');
f.onsubmit=async e=>{e.preventDefault();if(busy)return;i.value=i.value.trim();if(!i.checkValidity()||!/@[^@\\s]+\\.[^@\\s.]{2,}$/.test(i.value)){i.setAttribute('aria-invalid','true');say('Check your email address.',true);i.focus();return}
busy=true;b.textContent='One second...';let a={};try{a=await(await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'},signal:AbortSignal.timeout?.(15000)})).json()}catch{}busy=false;b.textContent='Get the newsletter';
if(a.status==='success')done('<p class="ok" tabindex="-1"><b>Check your email.</b><span>Click the button inside to confirm.</span><span>Not there? Look in your spam.</span></p>');
else if(a.status==='quarantined'&&/^https:\\/\\/app\\.(kit|convertkit)\\.com\\//.test(a.url)){done('<p class="ok" tabindex="-1"><b>One last step.</b><span>Show that you are not a robot.</span></p><a class="btn" target="_blank" rel="noopener">Continue</a>');f.lastChild.href=a.url}
else say(a.status==='failed'?'Check your email address.':'It did not work, try again.',true)}}</script>"""

ext = chips(f'<li class="x"><span><i>.</i>{e}</span></li>' for e in ("com", "ai", "io", "eth", "si"))
app = chips(f"<li>{s}{a}</li>" for a, s in APPS.items())
# folder: Google title, Google description, title on the page, lines under it, the rest of the top, the page
PAGES = {
    "Domains": ("Find a Domain Name for Your Business", "Tell me your idea. I find 5 available domain names for your business, each one checked at the registry and ready to register.",
                "Find a domain name for your business", ["Tell me your idea.", "I find the names still available."], ext + START, domains),
    "Usernames": ("Find an Available Username", "Is your username taken? I find an available username for X, Instagram, TikTok and YouTube, easy to say and ready to register.",
                  "Find an available username", ["Tell me your idea.", "I find the username still available."], app + START, usernames),
    "Prices": ("Prices | Domains & Usernames", "5 levels, from the daily newsletter to the full brand. Pick a domain, a username or both. Every name I send is available.",
               "Prices", ["Every name I send is available.", "No reseller, no crazy price."], "", prices),
    "Newsletter": ("Domain Newsletter | Names & Sales", "Names, top sales and tips, every day. 5 available .com names, the biggest domain sales and one tip, in one short email.",
                   "Names, top sales and tips, every day", ["One short email a day."], FORM, newsletter),
    "Questions": ("Questions | Domains & Usernames", "How it works and delivery. Is the domain included, is the name really available, how long does it take: short answers.",
                  "Your questions", ["Short answers, before you start."], "", questions),
}
for name, (title, desc, h1, lines, more, body) in PAGES.items():
    if len(title) > 37:
        raise SystemExit(f"Title too long for one line on Google: {title}")
    url = f"https://usethisname.com/{name.lower()}/"
    foot = "".join(f'<a href="../{l.lower()}/"{" aria-current=page" if l == name else ""}>{l}</a>' for l in LINKS)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>/* www and http go to the one address */if(/^(www\\.)?usethisname\\.com$/.test(location.hostname)&&(location.hostname[0]==="w"||location.protocol==="http:"))location.replace("https://usethisname.com"+location.pathname+location.search+location.hash)</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="https://usethisname.com/share.jpg?v=6"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="../icon-48.png?v=7"><link rel="icon" type="image/png" sizes="96x96" href="../icon-96.png?v=7"><link rel="icon" type="image/png" sizes="192x192" href="../icon-192.png?v=7"><link rel="icon" type="image/svg+xml" sizes="any" href="../logo.svg?v=7"><link rel="apple-touch-icon" sizes="180x180" href="../icon-180.png?v=7"><link rel="manifest" href="../site.webmanifest?v=7">
<style>
{CSS}
</style>
</head>
<body><header class="top in"><a href="../"><img src="../block.svg" alt="usethisname: use this name before they do, home page" width="141" height="30"></a><a class="sm" href="../#levels">Start from $9</a></header>
<div class="head in"><h1>{esc(h1)}</h1><p>{'<br>'.join(lines)}</p>{more}</div>
<main class="in">
{body}</main>
<footer class="in"><a href="../">Home</a>{foot}<a href="{X}" target="_blank" rel="noopener">Contact</a><a href="../terms/">Terms</a><a href="../privacy/">Privacy</a></footer>{JS if name == "Newsletter" else ""}</body>
</html>
"""
    os.makedirs(os.path.join(out, name.lower()), exist_ok=True)
    open(os.path.join(out, name.lower(), "index.html"), "w", encoding="utf-8").write(page)
