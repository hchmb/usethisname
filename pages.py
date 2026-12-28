"""Builds the 6 pages that Google can show under usethisname.com: names/, domains/, usernames/, prices/, newsletter/ and questions/.
Run by build.py, or alone: python3 -I pages.py OUTPUT_FOLDER      (the folder of the site, it already has fonts/, block.svg and the icons)
Prices and Questions are read from src.html, so a price or an answer is changed in one place only.
The Google descriptions stay under 80 characters, so they are rarely cut.
Each page fits on one screen, phone and laptop, no scrolling (his ask, 28 December): a few lines, one button to the home page.
The words of Domains and Usernames follow what people type in Google (its suggestions, December 2026).
Titles stay under 38 characters: one line on Google, on phones too. No price in a title. Refunds are not on these pages: order box and Terms only."""
import html, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
src = open(os.path.join(here, "src.html"), encoding="utf-8").read()
X = "https://x.com/itsdomainer"
KIT = re.search(r"KIT='(\d+)'", src).group(1)
APPS = {n: re.search(rf"[{{,]{n}:'(<svg.*?</svg>)'", src).group(1) for n in ("X", "Instagram", "TikTok", "YouTube")}
LINKS = ("Names", "Domains", "Usernames", "Prices", "Newsletter", "Questions")

CSS = """@font-face{font-family:"Hanken Grotesk";font-weight:400 800;font-display:swap;src:url(../fonts/hanken.woff2) format("woff2")}@font-face{font-family:"Outfit";size-adjust:79%;font-display:swap;src:url(../fonts/outfit.woff2) format("woff2")}
:root{color-scheme:dark;--gold:#FF7F66;--soft:#DCEBE2;--ln:#2A5E4B;--px:"Outfit",sans-serif}*{box-sizing:border-box}
body{margin:0;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;background:#0A2B21;color:#FFF1DC;font:400 17px/1.45 "Hanken Grotesk",sans-serif}p,h1{margin:0}a{color:var(--gold);text-underline-offset:3px}:focus-visible{outline:2px solid #fff;outline-offset:2px}
.in{padding-inline:max(16px,calc(50vw - 560px))}
.top{flex:none;display:flex;align-items:center;justify-content:space-between;height:64px;background:#0E3B2E}.top img{display:block;width:auto;height:30.24px}
main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-block:18px;text-align:center}
h1{font:400 clamp(29px,8.9vw,54px)/1.06 var(--px);color:var(--gold);text-wrap:balance}.say{margin-top:14px;color:var(--soft)}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:18px 0 0;padding:0;list-style:none}.chips li{display:flex;align-items:center;gap:7px;height:36px;padding:0 12px;border:1.5px solid #3C7D66;border-radius:12px;font:700 15px/1 "Hanken Grotesk",sans-serif}.chips svg{width:16px;height:16px;fill:currentColor}.chips .x{font:400 19px/1 var(--px);padding-bottom:2px}.chips i{font-style:normal;color:var(--gold)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;margin-top:22px;padding:5px 22px 7px;border:0;border-radius:12px;background:#FFF1DC;color:#0A2B21;font:400 25px/1 var(--px);text-decoration:none;cursor:pointer}.btn:hover{background:var(--gold)}
.home{display:inline-flex;align-items:center;justify-content:center;min-height:42px;margin-top:12px;padding:4px 18px 6px;border:1.5px solid #3C7D66;border-radius:12px;color:#FFF1DC;font:400 19px/1 var(--px);text-decoration:none}.home:hover{color:var(--gold);border-color:var(--gold)}
.list{width:min(100%,540px);margin:14px 0 0;padding:0;list-style:none;text-align:left}.list li{border-bottom:1.5px solid var(--ln)}.list li:last-child{border:0}
.lvl li{display:flex;align-items:center;gap:12px;padding:8px 0;font:400 clamp(19px,5.6vw,23px)/1.1 var(--px);white-space:nowrap}.lvl i{flex:none;display:grid;place-items:center;width:32px;height:36px;border-radius:9px;background:var(--b);color:var(--f);font-style:normal}.lvl strong{margin-left:auto;font-weight:400;color:var(--gold)}
.qa li{padding:9px 0 10px}.qa b{display:block;font:400 clamp(18px,5.4vw,22px)/1.2 var(--px)}.qa span{display:block;margin-top:2px;font-size:min(16px,4.4vw);color:var(--soft)}
form{width:min(100%,340px);margin-top:18px}form label{display:block;text-align:left;font-weight:700}form input{display:block;width:100%;height:46px;margin-top:8px;padding:0 14px;border:1.5px solid #3C7D66;border-radius:12px;background:#0E3B2E;color:#FFF1DC;font:400 17px/1 "Hanken Grotesk",sans-serif}form input::placeholder{color:#9DBDAE;opacity:1}form input[aria-invalid]{border-color:var(--gold)}form .btn{width:100%;margin-top:10px}form p{margin-top:10px;font-size:14px;color:var(--soft)}form .bad{color:#FF9C88}form .ok{font-size:15px}.ok b{display:block;font:400 22px/1.3 var(--px);color:#FFF1DC}.ok span{display:block}.pv{margin-top:4px;font-size:14px}
footer{flex:none;border-top:1.5px solid var(--ln);padding-block:14px 16px;display:flex;flex-wrap:wrap;justify-content:center;gap:4px clamp(9px,3.2vw,26px);font-size:clamp(12.5px,3.5vw,15px)}footer a{color:var(--soft);text-decoration:none}footer a:hover{color:var(--gold)}footer [aria-current]{color:#FFF1DC;font-weight:700}
@media(min-width:900px){.say{margin-top:18px;font-size:20px}.list{margin-top:20px}.qa span{font-size:17px}.btn{margin-top:28px}}
@media(max-width:479px){footer{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-around;gap:2px 20px;padding-block:10px 12px;font-size:14px}.chips{gap:6px}.chips li{gap:5px;padding:0 9px;font-size:13px}.chips svg{width:14px;height:14px}}
@media(max-width:385px){.chips{gap:4px}.chips li{padding:0 7px;gap:4px;font-size:12.5px}}
@media(max-width:350px){body{font-size:15px}}
@media(max-height:740px){.lvl li{padding:4px 0}.lvl i{height:31px}.lvl{margin-top:10px}.lvl~.btn{margin-top:14px}}
@media(max-height:620px){.lvl li{padding:3px 0}main{padding-block:10px}.qa li{padding:5px 0 6px}.btn{margin-top:14px}form{margin-top:12px}form .btn{margin-top:8px}form p{margin-top:6px}.pv{margin-top:0}.say{margin-top:9px}.home{margin-top:9px}}"""

esc = lambda t: html.escape(t, quote=False)
chips = lambda l: '<ul class="chips">' + "".join(l) + "</ul>"
say = lambda *l: f'<p class="say">{"<br>".join(l)}</p>'
btn = lambda word, part: f'<a class="btn" href="../#{part}">{word}</a>'

# the 5 levels, name and price as they are on the home page
levels = re.findall(r'<details name="lv"[^>]*style="([^"]+)"><summary><i>(\d)</i><div><h3>(.*?)</h3>.*?<strong>(.*?)</strong>', src, re.S)
if len(levels) != 5:
    raise SystemExit(f"pages.py read {len(levels)} levels in src.html, not 5")
prices = '<ul class="list lvl">' + "".join(f'<li style="{c}"><i>{n}</i>{t}<strong>{p}</strong></li>' for c, n, t, p in levels) + "</ul>"

# 4 questions of the home page, with the first line of their answer
faq = dict(re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", src, re.S))
ASK = ("Is the domain included?", "Is the name really available?", "Can I choose the extension?", "Do you check the usernames too?")
questions = '<ul class="list qa">' + "".join(f"<li><b>{q}</b><span>{faq[q].split('<br>')[0]}</span></li>" for q in ASK) + "</ul>"

FORM = f"""<form id="nl" method="post" action="https://app.kit.com/forms/{KIT}/subscriptions"><label for="nle">Your email</label><input id="nle" name="email_address" type="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="254" placeholder="you@email.com" required><button class="btn" type="submit">Get the newsletter</button><p id="nlm" role="status">Unsubscribe in one click, anytime.</p></form><p class="pv"><a href="../privacy/">Privacy</a></p>"""
# the same answers as level 1 on the home page (KIT in src.html)
JS = """<script>{const f=document.getElementById('nl'),i=document.getElementById('nle'),m=document.getElementById('nlm'),b=f.querySelector('button');let busy=false;f.noValidate=true;const say=(t,bad)=>{m.textContent=t;m.classList.toggle('bad',!!bad)},done=h=>{f.innerHTML=h;f.firstChild.focus({preventScroll:true})};i.oninput=()=>i.removeAttribute('aria-invalid');
f.onsubmit=async e=>{e.preventDefault();if(busy)return;i.value=i.value.trim();if(!i.checkValidity()||!/@[^@\\s]+\\.[^@\\s.]{2,}$/.test(i.value)){i.setAttribute('aria-invalid','true');say('Check your email address.',true);i.focus();return}
busy=true;b.textContent='One second...';let a={};try{a=await(await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'},signal:AbortSignal.timeout?.(15000)})).json()}catch{}busy=false;b.textContent='Get the newsletter';
if(a.status==='success')done('<p class="ok" tabindex="-1"><b>Check your email.</b><span>Click the button inside to confirm.</span><span>Not there? Look in your spam.</span></p>');
else if(a.status==='quarantined'&&/^https:\\/\\/app\\.(kit|convertkit)\\.com\\//.test(a.url)){done('<p class="ok" tabindex="-1"><b>One last step.</b><span>Show that you are not a robot.</span></p><a class="btn" target="_blank" rel="noopener">Continue</a>');f.lastChild.href=a.url}
else say(a.status==='failed'?'Check your email address.':'It did not work, try again.',true)}}</script>"""

ext = chips(f'<li class="x"><span><i>.</i>{e}</span></li>' for e in ("com", "ai", "io", "eth", "si"))
kind = chips(f"<li>{k}</li>" for k in ("App", "Shop", "AI startup", "YouTube channel"))
app = chips(f"<li>{s}{a}</li>" for a, s in APPS.items())
# folder: Google title, Google description, title on the page, the rest of the page
PAGES = {
    "Names": ("Names | Find a Name for Your Business", "Find a name for your business, app or channel. All available, ready to register.", "Find a name for your business",
              say("Is your brand name taken?", "I find a better one, still available.", "All checked, ready to register.") + kind + btn("Start from $9", "levels")),
    "Domains": ("Domains | Find a Domain Name", "Find a domain name for you or your business. All available, ready to register.", "Find a domain name for you or your business",
                say("Is your domain name taken?", "I find available domain names.", "All checked, ready to register.") + ext + btn("Start from $9", "levels")),
    "Usernames": ("Usernames | Find Available Usernames", "Find yours on X, Instagram, TikTok, YouTube. All available, ready to register.", "Find an available username",
                  say("Is your username taken?", "I find available usernames.", "All checked, ready to register.") + app + btn("Start from $9", "levels")),
    "Prices": ("Prices | Name Finding Service", "I find the name, you register it yourself. Start from $9, up to the full brand.", "Prices", say("You pay for my search, not for the name.", "I find it, you register it yourself.") + prices + btn("Pick my level", "levels")),
    "Newsletter": ("Newsletter | Names & Top Sales", "Names, top sales and tips, every day. One short email, unsubscribe anytime.", "Names, top sales and tips, every day",
                   say("5 available .com names a day.", "The top domain sales.", "One short email.") + FORM),
    "Questions": ("Questions | Domains & Usernames", "How it works, in short answers. Is the domain included? Is the name available?", "Your questions", questions + btn("All the questions", "faq")),
}
for name, (title, desc, h1, body) in PAGES.items():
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
<body><header class="top in"><a href="../"><img src="../block.svg" alt="usethisname: use this name before they do, home page" width="141" height="30"></a></header>
<main class="in"><h1>{esc(h1)}</h1>{body}<a class="home" href="../">Take me to the homepage</a></main>
<footer class="in">{foot}</footer>{JS if name == "Newsletter" else ""}</body>
</html>
"""
    os.makedirs(os.path.join(out, name.lower()), exist_ok=True)
    open(os.path.join(out, name.lower(), "index.html"), "w", encoding="utf-8").write(page)
