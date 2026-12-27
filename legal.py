"""Builds terms/ and privacy/ from legal.md, in the style of usethisname.com.
Run by build.py, or alone: python3 -I legal.py OUTPUT_FOLDER      (the folder of the site, it already has fonts/, header.svg and the icons)"""
import html, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
text = open(os.path.join(here, "legal.md"), encoding="utf-8").read()
DATE, MAIL, X = "27 December 2026", "hello@usethisname.com", "https://x.com/itsdomainer"
CSS = """@font-face{font-family:"Hanken Grotesk";font-weight:400 800;font-display:swap;src:url(../fonts/hanken.woff2) format("woff2")}@font-face{font-family:"Outfit";size-adjust:79%;font-display:swap;src:url(../fonts/outfit.woff2) format("woff2")}
:root{color-scheme:dark;--gold:#FF7F66;--soft:#D5E6DD;--ln:#2A5E4B;--px:"Outfit",sans-serif}*{box-sizing:border-box}
body{margin:0;background:#0A2B21;color:#FFF1DC;font:400 16px/1.5 "Hanken Grotesk",sans-serif}a{color:var(--gold);text-underline-offset:3px}:focus-visible{outline:2px solid #fff;outline-offset:2px}
.in{padding-inline:max(16px,calc(50vw - 560px))}.top{position:sticky;top:0;z-index:2;display:flex;align-items:center;justify-content:space-between;height:64px;background:#0E3B2E}.top img{display:block;width:auto;height:52px}
/* the sentence next to the logo in the header */
.tl{display:grid;font:800 clamp(21.5px,6.77vw,26.6px)/.853 "Outfit",sans-serif;letter-spacing:-.2px;text-align:left;white-space:nowrap;color:#FFF1DC}.tl em{font-style:normal;color:#FF7F66}
.top a:first-child{display:flex;align-items:center;gap:9px;text-decoration:none}
.top a+a{font:400 20px/1 var(--px);padding:8px 12px 10px;border:1.5px solid #3C7D66;border-radius:12px;color:#FFF1DC;text-decoration:none}.top a+a:hover,footer a:hover{color:var(--gold)}
.head{background:#0E3B2E;padding-block:26px 24px}h1{margin:0;font:400 clamp(44px,12vw,72px)/1 var(--px);color:var(--gold)}.head p{margin:8px 0 0;font-size:15px;color:var(--soft)}
main{padding-block:6px 40px}section{padding-block:18px;border-bottom:1.5px solid var(--ln)}section:last-child{border:0}h2{margin:0 0 6px;font:400 23px/1.1 var(--px);color:#FFF1DC}section p{margin:0;color:var(--soft)}
@media(min-width:900px){section{display:grid;grid-template-columns:420px 1fr;padding-block:24px}h2{font-size:28px;margin:0}section p{font-size:17px}}
footer{border-top:2px solid #3C7D66;padding-block:20px 26px;display:flex;flex-wrap:wrap;gap:12px 26px;font-size:15px}footer a{color:var(--soft);text-decoration:none}"""

for name, other in (("Terms", "Privacy"), ("Privacy", "Terms")):
    part = re.search(rf"^# {name}\n(.*?)(?=^# |\Z)", text, re.S | re.M).group(1)
    rows = ""
    for title, body in re.findall(r"^## (.+)\n((?:.+\n?)+)", part, re.M):
        lines = [html.escape(l, quote=False).replace(MAIL, f'<a href="mailto:{MAIL}">{MAIL}</a>').replace("a message on X", f'<a href="{X}" target="_blank" rel="noopener">a message on X</a>') for l in body.strip().split("\n")]
        rows += f"<section><h2>{html.escape(title, quote=False)}</h2><p>{'<br>'.join(lines)}</p></section>\n"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>/* www and http go to the one address */if(/^(www\\.)?usethisname\\.com$/.test(location.hostname)&&(location.hostname[0]==="w"||location.protocol==="http:"))location.replace("https://usethisname.com"+location.pathname+location.search+location.hash)</script>
<title>{name}, usethisname</title>
<meta name="description" content="{name} of usethisname.com.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="https://usethisname.com/{name.lower()}/">
<link rel="icon" type="image/png" sizes="48x48" href="../icon-48.png?v=7"><link rel="icon" type="image/png" sizes="96x96" href="../icon-96.png?v=7"><link rel="icon" type="image/png" sizes="192x192" href="../icon-192.png?v=7"><link rel="icon" type="image/svg+xml" sizes="any" href="../logo.svg?v=7"><link rel="apple-touch-icon" sizes="180x180" href="../icon-180.png?v=7"><link rel="manifest" href="../site.webmanifest?v=7">
<style>
{CSS}
</style>
</head>
<body><header class="top in"><a href="../"><img src="../mark.svg" alt="usethisname, home page" width="52" height="52"><b class="tl"><span>use this name</span><em>before they do</em></b></a><a href="../">Home</a></header>
<div class="head in"><h1>{name}</h1><p>Last updated: {DATE}</p></div>
<main class="in">
{rows}</main>
<footer class="in"><a href="../">Home</a><a href="../{other.lower()}/">{other}</a><a href="{X}" target="_blank" rel="noopener">Contact</a></footer></body>
</html>
"""
    os.makedirs(os.path.join(out, name.lower()), exist_ok=True)
    open(os.path.join(out, name.lower(), "index.html"), "w", encoding="utf-8").write(page)
