"""Build Finviora Accounting's blog.

Run from the repository root:  python3 blog-src/build.py  (writes the listing into articles.html)

Reads the articles in blog-src/posts_extra.py (newest, shown first) and blog-src/posts_original.py,
then rewrites the blog section of resources.html (between the blog:start and blog:end markers),
every page in blog/ and sitemap.xml. Add a new article by adding a dict to the top of posts_extra.py.
"""
import html, json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "blog-src"))
from posts_extra import POSTS as EXTRA
from posts_original import POSTS as ORIGINAL

out_dir = root
page = (root / "articles.html").read_text(encoding="utf-8")
REVIEWED, REVIEWED_ISO = "December 22, 2026", "2026-12-22"
SITE = "https://finviora.pages.dev"
START, END = "<!-- blog:start -->", "<!-- blog:end -->"

if START in page:
    blog_start, blog_end = page.index(START), page.index(END) + len(END)
else:  # first run on the page as it was before the redesign
    blog_start = page.index('<style>\n#blog{')
    blog_end = page.index('</script>', page.index('<section id="blog">')) + len('</script>')

posts = []
for src in EXTRA + ORIGINAL:
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", src["body"]))).strip()
    posts.append(dict(src, text=text, mins=max(1, round(len(text.split()) / 200))))
slugs = [p["slug"] for p in posts]
assert len(slugs) == len(set(slugs)), "duplicate slug"

sectors = []
for p in posts:
    if p["sector"] not in sectors:
        sectors.append(p["sector"])
plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
attr = lambda s: html.escape(s, quote=True)

# ---------- listing section ----------
LIST_CSS = """<style>
#blog{scroll-margin-top:6rem}
#blog .intro{max-width:62ch}
.blog-tools{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:26px 0 8px}
.blog-search{position:relative;flex:1 1 280px;max-width:420px}
.blog-search input{margin:0;padding:13px 14px 13px 44px;border-radius:999px;background:white;border-color:#bccbe2}
.blog-search input:focus{outline:3px solid #a9c6f5;border-color:#1f47a8}
.blog-search svg{position:absolute;left:16px;top:50%;transform:translateY(-50%);width:18px;height:18px;color:#5a6a85;pointer-events:none}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{background:white;color:#0f2a5c;border:1px solid #bccbe2;border-radius:999px;padding:8px 14px;font:600 .9rem var(--sans)}
.chip span{color:#5a6a85;font-weight:400;margin-left:4px}
.chip:hover{background:#e8effc}
.chip[aria-pressed=true]{background:#12306a;border-color:#12306a;color:white}
.chip[aria-pressed=true] span{color:#a9c6f5}
.blog-count{font-size:.94rem;color:#4d5d78;margin:14px 0 0}
.posts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:18px}
.post-card{display:flex;flex-direction:column;background:white;border:1px solid #dde5f0;border-radius:18px;padding:24px;text-decoration:none;color:#0f2a5c;transition:transform .18s,box-shadow .18s,border-color .18s;position:relative;overflow:hidden}
.post-card:before{content:"";position:absolute;inset:0 0 auto;height:5px;background:var(--accent,#3b6fe0)}
.post-card:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(5,36,56,.12);border-color:#bccbe2}
.post-card[hidden]{display:none}
.post-card .tag{align-self:flex-start;font:bold .74rem var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--accent-ink,#1f47a8);background:var(--accent-bg,#e8effc);padding:5px 10px;border-radius:999px}
.post-card h3{font:normal 1.5rem/1.2 var(--serif);letter-spacing:-.02em;margin:16px 0 10px}
.post-card p{margin:0 0 18px;color:#364058;font-size:1rem}
.post-card .meta{margin-top:auto;display:flex;justify-content:space-between;gap:10px;font-size:.88rem;color:#5a6a85;border-top:1px solid #e6e9ef;padding-top:14px}
.post-card .meta b{color:#1f47a8}
.post-card.featured{grid-column:span 2;background:linear-gradient(120deg,#0b1d45,#1a3f8f);color:white;border:0;padding:34px}
.post-card.featured:before{display:none}
.post-card.featured .tag{background:#ffce77;color:#3d2a00}
.post-card.featured h3{font-size:clamp(1.8rem,3vw,2.4rem);max-width:22ch}
.post-card.featured p{color:#e8effc;max-width:52ch;font-size:1.06rem}
.post-card.featured .meta{color:#c3d4f2;border-color:rgba(255,255,255,.18)}
.post-card.featured .meta b{color:#9cc0ff}
.blog-empty{background:white;border:1px dashed #9eaecb;border-radius:18px;padding:30px;text-align:center;margin-top:18px}
.pager{display:flex;justify-content:center;align-items:center;gap:8px;margin:30px 0 10px;flex-wrap:wrap}
.pager button{background:white;color:#0f2a5c;border:1px solid #bccbe2;padding:10px 15px;min-width:44px;font-size:.95rem}
.pager button:hover:not(:disabled){background:#e8effc}
.pager button[aria-current=page]{background:#1f47a8;border-color:#1f47a8;color:white}
.blog-note{font-size:.88rem;color:#4d5d78;margin-top:22px}
@media(max-width:1000px){.posts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.posts{grid-template-columns:1fr}.post-card.featured{grid-column:auto;padding:26px}.blog-search{max-width:none}}
@media(prefers-reduced-motion:reduce){.post-card{transition:none}.post-card:hover{transform:none}}
</style>"""

ACCENTS = {  # sector -> (bar, tag ink, tag background)
    "Real estate": ("#04ae93", "#00665d", "#e4f6f1"),
    "E-commerce": ("#3a7bd5", "#1d4f99", "#e5eefb"),
    "Consulting": ("#8a5cd1", "#5b3699", "#f0e9fb"),
    "Construction": ("#e09a2b", "#7a4a00", "#fff1d9"),
    "Restaurants": ("#d9604c", "#8f2e1f", "#fde8e4"),
    "Employers": ("#2f57b4", "#132e6e", "#e2e8f7"),
    "Software consulting": ("#4f6bed", "#2b3f9e", "#e8ecfd"),
    "Government contracts": ("#34506b", "#1e3347", "#e6edf3"),
    "Payroll": ("#c0577a", "#7d2848", "#fbe8ef"),
    "AR & AP": ("#1f8a5b", "#0f5c3b", "#e3f5ec"),
    "Event management": ("#d9822b", "#7a4300", "#fdf0e1"),
    "Product companies": ("#6a5acd", "#3f3290", "#eeebfb"),
    "Investment accounting": ("#a16207", "#713f12", "#fdf6e3"),
}
style_vars = lambda s: "--accent:%s;--accent-ink:%s;--accent-bg:%s" % ACCENTS.get(s, ACCENTS["Real estate"])

def card(p, i):
    search = attr((p["title"] + " " + p["deck"] + " " + p["sector"] + " " + p["topic"] + " " + p["text"]).lower())
    return (f'<a class="post-card{" featured" if i == 0 else ""}" href="/blog/{p["slug"]}" data-sector="{attr(p["sector"])}" '
            f'data-search="{search}" style="{style_vars(p["sector"])}">'
            f'<span class="tag">{p["sector"]} · {p["topic"]}</span><h3>{p["title"]}</h3><p>{p["deck"]}</p>'
            f'<span class="meta"><span>{p["mins"]} min read</span><b>Read article →</b></span></a>')

chips = ['<button class="chip" type="button" data-sector="" aria-pressed="true">All<span>%d</span></button>' % len(posts)]
chips += ['<button class="chip" type="button" data-sector="%s" aria-pressed="false">%s<span>%d</span></button>'
          % (attr(s), s, sum(p["sector"] == s for p in posts)) for s in sectors]

LIST_JS = """<script>
(()=>{
const PER_PAGE=6,box=document.querySelector('#blog'),q=box.querySelector('#blogSearch'),chips=[...box.querySelectorAll('.chip')],
cards=[...box.querySelectorAll('.post-card')],pager=box.querySelector('.pager'),count=box.querySelector('.blog-count'),empty=box.querySelector('.blog-empty');
let sector='',page=1;
// old links such as /resources#tenant-deposits now open the article page
function legacy(){const old=location.hash.slice(1);if(old&&cards.some(c=>c.getAttribute('href')==='/blog/'+old)){location.replace('/blog/'+old);return true}}
window.addEventListener('hashchange',legacy);if(legacy())return;
function render(scroll){
const terms=q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
const match=cards.filter(c=>(!sector||c.dataset.sector===sector)&&terms.every(t=>c.dataset.search.includes(t)));
// the featured card is two columns wide, so the unfiltered first page holds one card fewer
const lead=!sector&&!terms.length?PER_PAGE-1:PER_PAGE,start=p=>p===1?0:lead+(p-2)*PER_PAGE;
const pages=match.length<=lead?1:1+Math.ceil((match.length-lead)/PER_PAGE);page=Math.min(page,pages);
const shown=match.slice(start(page),page===1?lead:start(page)+PER_PAGE);
const plain=lead<PER_PAGE&&page===1;
cards.forEach(c=>{c.hidden=!shown.includes(c);c.classList.toggle('featured',plain&&c===cards[0])});
empty.hidden=match.length>0;
count.textContent=match.length?`Showing ${start(page)+1}–${start(page)+shown.length} of ${match.length} article${match.length>1?'s':''}`:'';
pager.innerHTML='';
if(pages>1){
const add=(label,p,opts={})=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.disabled=!!opts.disabled;
if(opts.current)b.setAttribute('aria-current','page');if(opts.aria)b.setAttribute('aria-label',opts.aria);
b.onclick=()=>{page=p;render(true)};pager.append(b)};
add('← Prev',page-1,{disabled:page===1,aria:'Previous page'});
for(let i=1;i<=pages;i++)add(String(i),i,{current:i===page,aria:'Page '+i});
add('Next →',page+1,{disabled:page===pages,aria:'Next page'});
}
if(scroll)box.scrollIntoView();
}
chips.forEach(c=>c.onclick=()=>{sector=c.dataset.sector;page=1;chips.forEach(x=>x.setAttribute('aria-pressed',x===c));render()});
q.addEventListener('input',()=>{page=1;render()});
box.querySelector('.blog-reset').onclick=()=>{q.value='';sector='';page=1;chips.forEach((x,i)=>x.setAttribute('aria-pressed',i===0));render();q.focus()};
const want=new URLSearchParams(location.search).get('industry'),pre=want&&chips.find(c=>c.dataset.sector.toLowerCase()===want.toLowerCase());
if(pre){sector=pre.dataset.sector;chips.forEach(x=>x.setAttribute('aria-pressed',x===pre))}
render();
})();
</script>"""

listing = f"""{START}
{LIST_CSS}
<section id="blog">
<div class="blog-tools">
<label class="blog-search"><span class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search articles</span>
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
<input id="blogSearch" type="search" placeholder="Search articles" autocomplete="off"></label>
<div class="chips" role="group" aria-label="Filter by industry">{''.join(chips)}</div>
</div>
<p class="blog-count" aria-live="polite"></p>
<div class="posts">
{chr(10).join(card(p, i) for i, p in enumerate(posts))}
</div>
<div class="blog-empty" hidden><p><b>No articles match your search.</b></p><button class="blog-reset" type="button">Clear search and filters</button></div>
<nav class="pager" aria-label="Blog pages"></nav>
<p class="blog-note">Reviewed {REVIEWED}. Examples are illustrative. Check current federal, state and local requirements with a qualified adviser before applying them to your business.</p>
</section>
{LIST_JS}
{END}"""

new_page = page[:blog_start] + listing + page[blog_end:]
(out_dir / "articles.html").write_text(new_page, encoding="utf-8")

# ---------- article pages ----------
base_css = re.search(r"<style>\s*(.*?)\s*</style>", page, re.S).group(1)  # the first style block only
header = re.search(r"<header.*?</header>", page, re.S).group(0)

POST_CSS = """
.crumbs{font-size:.92rem;color:#c3d4f2;margin-bottom:18px}.crumbs a{color:#9cc0ff}
.post-hero{padding-block:54px 46px}.post-hero h1{font-size:clamp(2.2rem,5vw,3.8rem);max-width:20ch}
.post-hero .deck{font-size:1.2rem;color:#e8effc;max-width:56ch;margin:0}
.post-hero .tag{display:inline-block;font:bold .78rem var(--sans);letter-spacing:.1em;text-transform:uppercase;background:#ffce77;color:#3d2a00;padding:6px 12px;border-radius:999px}
.post-meta{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:22px;font-size:.92rem;color:#c3d4f2}
.post-wrap{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:40px;padding-block:44px;align-items:start}
.post-body{background:white;border:1px solid #dde5f0;border-radius:20px;padding:clamp(22px,4vw,48px);font-size:1.08rem;line-height:1.75}
.post-body>p:first-child{font-size:1.2rem;color:#121e39}
.post-body h3{font:normal 1.7rem/1.2 var(--serif);letter-spacing:-.02em;margin:34px 0 12px}
.post-body .case{background:#fff6dd;border-left:5px solid #ffc054;padding:18px 22px;border-radius:12px;margin:26px 0}
.post-body .case b{font:bold .8rem var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#7a4a00}
.post-body .case p{margin:8px 0 0}
.post-body ul{padding-left:0;list-style:none}.post-body li{position:relative;padding-left:34px;margin:14px 0}
.post-body li:before{content:"✓";position:absolute;left:0;top:2px;width:22px;height:22px;border-radius:50%;background:#e8effc;color:#1f47a8;font:bold .8rem/22px var(--sans);text-align:center}
.post-body>a{display:inline-block;margin-top:14px;font-weight:bold}
.post-body .sources a{display:block;margin-top:10px;font-weight:bold}
.post-body .money{overflow-x:auto;margin:24px 0;border:1px solid #dde5f0;border-radius:12px}
.post-body .money table{font-size:.98rem;font-variant-numeric:tabular-nums}
.post-body .money th{position:static;text-align:right}
.post-body .money td:first-child,.post-body .money th:first-child{text-align:left;white-space:normal}
.post-body .money tr.total td{font-weight:bold;background:#f3f6fb;border-top:2px solid #0f2a5c}
.post-body .money tr.sub td:first-child{padding-left:24px}
.post-body .money td.lead{text-align:left;font:bold .78rem var(--sans);letter-spacing:.1em;text-transform:uppercase;color:#2350b8;padding-top:16px}
.disclaimer{font-size:.9rem;color:#4d5d78;border-top:1px solid #e6e9ef;margin-top:30px;padding-top:18px}
.side{position:sticky;top:20px;display:grid;gap:18px}
.side .box{background:white;border:1px solid #dde5f0;border-radius:18px;padding:22px}
.side h4{margin:0 0 10px;font:bold .8rem var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#2350b8}
.side .cta{background:linear-gradient(120deg,#0b1d45,#1a3f8f);color:white;border:0}.side .cta p{color:#e8effc;font-size:.98rem}
.side .cta h4{color:#ffce77}.side .cta a{color:white}
#copyLink{width:100%;background:#e8effc;color:#0f2a5c}#copyLink:hover{background:#c9d4ee}
.related{padding-block:10px 50px}.related h2{font-size:clamp(1.8rem,3vw,2.4rem)}
.rel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rel a{display:block;background:white;border:1px solid #dde5f0;border-top:5px solid #3b6fe0;border-radius:16px;padding:20px;text-decoration:none;color:#0f2a5c;transition:transform .18s,box-shadow .18s}
.rel a:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(5,36,56,.1)}
.rel small{font-size:.72rem}.rel strong{display:block;font:normal 1.3rem/1.25 var(--serif);margin-top:8px}
.prevnext{display:flex;justify-content:space-between;gap:16px;margin-top:26px;flex-wrap:wrap}
.prevnext a{font-weight:bold;max-width:48%}
@media(max-width:900px){.post-wrap{grid-template-columns:1fr}.side{position:static}.rel{grid-template-columns:1fr}.prevnext a{max-width:100%}}
"""

blog_dir = out_dir / "blog"
blog_dir.mkdir(parents=True, exist_ok=True)
for i, p in enumerate(posts):
    same = [q for q in posts if q is not p and q["sector"] == p["sector"]]
    others = [q for q in posts if q is not p and q not in same]
    related = (same + others)[:3]
    prev_p, next_p = posts[i - 1] if i else None, posts[i + 1] if i + 1 < len(posts) else None
    url = f"{SITE}/blog/{p['slug']}"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": plain(p["title"]),
          "description": plain(p["deck"]), "dateModified": REVIEWED_ISO, "mainEntityOfPage": url,
          "articleSection": p["sector"], "publisher": {"@type": "Organization", "name": "Finviora Accounting",
          "logo": {"@type": "ImageObject", "url": SITE + "/finviora-mark.png"}}}
    rel_html = "".join(f'<a href="/blog/{q["slug"]}" style="border-top-color:{ACCENTS[q["sector"]][0]}"><small>{q["sector"]} · {q["topic"]}</small><strong>{q["title"]}</strong></a>' for q in related)
    pn = (f'<a href="/blog/{prev_p["slug"]}">← {prev_p["title"]}</a>' if prev_p else "<span></span>") + \
         (f'<a href="/blog/{next_p["slug"]}" style="text-align:right">{next_p["title"]} →</a>' if next_p else "")
    doc = f"""<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="google-adsense-account" content="ca-pub-9417029205877374"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{plain(p["title"])} | Finviora Accounting</title>
<meta name="description" content="{attr(plain(p["deck"]))}">
<link rel="canonical" href="{url}"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/finviora-mark.png">
<meta property="og:type" content="article"><meta property="og:title" content="{attr(plain(p["title"]))}"><meta property="og:description" content="{attr(plain(p["deck"]))}"><meta property="og:url" content="{url}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
{base_css}{POST_CSS}</style><link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/theme.css"><script src="/theme.js" defer></script></head><body>
{header}
<div class="hero wrap post-hero"><div class="crumbs"><a href="/">Home</a> / <a href="/articles">Articles</a> / {p["sector"]}</div>
<span class="tag">{p["sector"]} · {p["topic"]}</span><h1>{p["title"]}</h1><p class="deck">{p["deck"]}</p>
<div class="post-meta"><span>By Finviora Accounting</span><span>Reviewed <time datetime="{REVIEWED_ISO}">{REVIEWED}</time></span><span>{p["mins"]} min read</span></div></div>
<main class="wrap post-wrap"><article class="post-body">
{p["body"]}
<p class="disclaimer">Examples are illustrative. Check current federal, state and local requirements with a qualified adviser before applying them to your business.</p>
<div class="prevnext">{pn}</div>
</article>
<aside class="side"><div class="box"><h4>Share this article</h4><button id="copyLink" type="button">Copy link</button></div>
<div class="box cta"><h4>Need help with your books?</h4><p>Finviora Accounting helps U.S. businesses and property owners keep clean, reconciled records.</p><a class="download" href="/#consultation" style="background:#ffce77;color:#3d2a00">Send a message</a></div>
<div class="box"><h4>Free tools</h4><p style="margin:0;font-size:.98rem"><a href="/tools">Rental &amp; mortgage calculators</a><br><a href="/tools#excel">Excel templates</a><br><a href="/resources">Accounting guides</a></p></div></aside></main>
<section class="related"><h2>Keep reading</h2><div class="rel">{rel_html}</div><p style="margin-top:24px"><a href="/articles">← All articles</a></p></section>
<footer><p>© Finviora Accounting. <a href="/">Home</a><a href="/tools">Tools</a><a href="/resources">Resources</a><a href="/articles">Articles</a><a href="/about">About</a><a href="/contact">Contact</a><a href="/privacy">Privacy policy</a><a href="/terms">Terms</a></p></footer>
<script>document.getElementById('copyLink').onclick=async e=>{{try{{await navigator.clipboard.writeText(location.href);e.target.textContent='Link copied ✓'}}catch{{e.target.textContent=location.href}}}}</script>
</body></html>"""
    (blog_dir / f"{p['slug']}.html").write_text(doc, encoding="utf-8")

urls = ["", "tools", "resources", "articles", "about", "contact", "privacy", "terms"] + ["blog/" + p["slug"] for p in posts]
(out_dir / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}/{u}</loc><lastmod>{REVIEWED_ISO}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
print(len(posts), "articles:", ", ".join(slugs))
