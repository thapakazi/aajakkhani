# Run from gen.py (exec'd there): uses page, D, SECTIONS, img, slug, e, OUT.
# Splits the shared CSS into site.css and writes one detail page per dish to dishes/<slug>.html
# from the research JSON in build/details/*.json.
import glob

ROOT = os.path.dirname(os.path.abspath(OUT))
HERE = os.path.dirname(os.path.abspath(__file__))

css = re.search(r"<style>\n(.*?)</style>", page, re.S).group(1)
DETAIL_CSS = """
/* detail pages */
.wrap.narrow { max-width:780px; }
.recipe-head { padding:22px 0 6px; }
.back { font-size:.9rem; text-decoration:none; }
.recipe-head h1 { font-size:clamp(1.8rem,6vw,2.6rem); margin:14px 0 4px; }
.recipe-head .np { font-size:1.15rem; display:block; margin-bottom:8px; }
.tagline { font-size:1.1rem; margin:0 0 6px; }
.aka { color:var(--muted); font-size:.9rem; margin:0 0 14px; }
.hero { width:100%; aspect-ratio:16/9; object-fit:cover; border-radius:14px; display:block; background:var(--soft); }
.hero-credit { color:var(--muted); font-size:.75rem; margin:6px 0 0; }
.hero-credit a { color:inherit; }
.facts { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:1px; background:var(--line); border:1px solid var(--line); border-radius:12px; overflow:hidden; margin:18px 0; }
.facts div { background:var(--surface); padding:10px 14px; }
.facts dt { font-size:.72rem; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }
.facts dd { margin:2px 0 0; font-size:.95rem; }
.toc { display:flex; flex-wrap:wrap; gap:6px; padding:12px 0; border-top:1px solid var(--line); border-bottom:1px solid var(--line); }
.toc a { font-size:.85rem; text-decoration:none; background:var(--soft); color:var(--ink); padding:3px 11px; border-radius:999px; }
.sec { padding-top:12px; }
.sec h2 { font-size:1.5rem; margin:26px 0 10px; color:var(--accent); }
.sec h3 { font-size:.85rem; font-family:inherit; text-transform:uppercase; letter-spacing:.05em; color:var(--muted); margin:18px 0 6px; }
.sec ul, .sec ol { padding-left:22px; margin:8px 0; }
.sec li { margin:6px 0; }
.note { background:var(--soft); border-radius:12px; padding:12px 16px; margin:18px 0 0; }
.shop ul { list-style:none; padding:0; }
.shop li { margin:0; border-bottom:1px solid var(--line); }
.shop label { display:flex; gap:12px; padding:10px 2px; cursor:pointer; align-items:flex-start; }
.shop input { width:20px; height:20px; margin-top:3px; flex:0 0 auto; accent-color:var(--accent); }
.shop li.got { color:var(--muted); text-decoration:line-through; }
.steps > ol { list-style:none; padding:0; counter-reset:step; }
.steps > ol > li { counter-increment:step; position:relative; padding:14px 0 14px 52px; border-bottom:1px solid var(--line); margin:0; }
.steps > ol > li::before { content:counter(step); position:absolute; left:0; top:14px; width:36px; height:36px; border-radius:50%; background:var(--accent); color:var(--accent-ink); display:grid; place-items:center; font-weight:700; }
.right { background:var(--good-bg); border-radius:14px; padding:4px 18px 10px; margin-top:24px; }
.right h2 { color:var(--good); margin-top:16px; }
.sources li { font-size:.9rem; overflow-wrap:anywhere; }
.credits { list-style:none; padding:0; margin:8px 0 0; columns:2 420px; column-gap:28px; font-size:.85rem; color:var(--muted); }
.credits li { break-inside:avoid; padding:6px 0; border-bottom:1px solid var(--line); line-height:1.45; }
.credits a { color:inherit; }
.credits a.plain strong { color:var(--ink); }
.pager { display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; margin:34px 0 0; }
.watch { display:grid; grid-template-columns:minmax(0,3fr) minmax(0,2fr); gap:16px; margin:18px 0 6px; }
@media (max-width:640px) { .watch { grid-template-columns:minmax(0,1fr); } }
.vid, .art { background:var(--surface); border:1px solid var(--line); border-radius:14px; overflow:hidden; display:flex; flex-direction:column; }
.player { position:relative; aspect-ratio:16/9; background:#000; display:block; width:100%; border:0; padding:0; cursor:pointer; }
.player img { width:100%; height:100%; object-fit:cover; display:block; opacity:.85; transition:opacity .2s; }
.player:hover img, .player:focus-visible img { opacity:1; }
.player .play { position:absolute; inset:0; margin:auto; width:68px; height:48px; border-radius:14px; background:#c4302b; display:grid; place-items:center; box-shadow:0 2px 10px rgba(0,0,0,.4); }
.player .play::after { content:""; border-style:solid; border-width:10px 0 10px 17px; border-color:transparent transparent transparent #fff; margin-left:4px; }
.player iframe { position:absolute; inset:0; width:100%; height:100%; border:0; }
.vid-body, .art-body { padding:12px 16px 14px; display:flex; flex-direction:column; gap:6px; flex:1; }
.vid-body h3, .art-body h3 { margin:0; font-size:1.05rem; }
.vid-body p, .art-body p { margin:0; font-size:.9rem; color:var(--muted); line-height:1.45; }
.kicker { font-size:.72rem; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }
.vid-body .links, .art-body .links { margin-top:auto; padding-top:6px; display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
.blocked { font-size:.85rem; color:var(--muted); }
@media print { body { background:#fff; color:#000; font-size:11pt; } .back,.toc,footer,.hero,.pager,.watch { display:none; } .steps > ol > li { break-inside:avoid; } }
"""
open(os.path.join(ROOT, "site.css"), "w").write(css + DETAIL_CSS)
index = page.replace("<style>\n" + css + "</style>", '<link rel="stylesheet" href="site.css">')
open(OUT, "w").write(index)

details = {}
for f in sorted(glob.glob(os.path.join(HERE, "details", "*.json"))):
    for x in json.load(open(f)):
        details[x["slug"]] = x

media = {}
for f in sorted(glob.glob(os.path.join(HERE, "media", "*.json"))):
    for x in json.load(open(f)):
        media[x["slug"]] = x

def watch_block(m):
    if not m or not (m.get("video") or m.get("article")):
        return ""
    out = ""
    v = m.get("video")
    if v:
        vid = v["id"]
        thumb = f"../images/video/{vid}.jpg" if os.path.exists(os.path.join(ROOT, "images", "video", vid + ".jpg")) else ""
        yt = f"https://www.youtube.com/watch?v={vid}"
        img_ = f'<img src="{e(thumb)}" alt="">' if thumb else ""
        lang = f" · {e(v['lang'])}" if v.get("lang") else ""
        out += f'''<div class="vid"><button class="player" type="button" data-id="{e(vid)}" aria-label="Play video: {e(v['title'])}">{img_}<span class="play"></span></button>
  <div class="vid-body"><span class="kicker">Watch · {e(v['channel'])}{lang}</span><h3>{e(v['title'])}</h3><p>{e(v.get('why',''))}</p>
  <div class="links"><a class="btn" href="{e(yt)}" target="_blank" rel="noopener">Watch on YouTube ↗</a><span class="blocked" hidden>The video can't play inside this page here. Use the link to watch it.</span></div></div></div>'''
    a = m.get("article")
    if a:
        out += f'''<div class="art"><div class="art-body"><span class="kicker">Read · {e(a['site'])}</span><h3>{e(a['title'])}</h3><p>{e(a.get('why',''))}</p>
  <div class="links"><a class="btn primary" href="{e(a['url'])}" target="_blank" rel="noopener">Read the article ↗</a></div></div></div>'''
    return f'<section id="watch" class="watch" aria-label="Watch and read">{out}</section>'

def paras(xs):
    return "".join(f"<p>{e(p)}</p>" for p in (xs or []))

def ul(xs, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in xs) + "</ul>" if xs else ""

sec_title = {s[0]: s[1] for s in SECTIONS}
os.makedirs(os.path.join(ROOT, "dishes"), exist_ok=True)
missing = []
for k, x in enumerate(D):
    sl = slug(x["n"])
    d = details.get(sl)
    if not d:
        missing.append(sl)
        d = {}
    i = img(x["f"])
    secs = []  # (id, title, html, cls)
    if d.get("about"): secs.append(("about", "What it is", paras(d["about"]), ""))
    if d.get("culture"): secs.append(("culture", "Where it comes from", paras(d["culture"]), ""))
    if d.get("ingredients"):
        body = ""
        for g in d["ingredients"]:
            if g.get("group"): body += f"<h3>{e(g['group'])}</h3>"
            body += "<ul>" + "".join(f'<li><label><input type="checkbox">{e(it)}</label></li>' for it in g["items"]) + "</ul>"
        secs.append(("shopping-list", "Shopping list", body, "shop"))
    if d.get("steps"):
        secs.append(("steps", "Steps", "<ol>" + "".join(f"<li>{e(s_)}</li>" for s_ in d["steps"]) + "</ol>", "steps"))
    if d.get("looks_right"): secs.append(("looks-right", "What right looks like", ul(d["looks_right"]), "right"))
    if d.get("tips"): secs.append(("tips", "Tips and swaps", ul(d["tips"]), ""))
    if d.get("variations"): secs.append(("variations", "Variations", ul(d["variations"]), ""))
    if d.get("serve_with"): secs.append(("serve-with", "Serve it with", ul(d["serve_with"]), ""))
    if d.get("sources"):
        src = '<ul class="sources">' + "".join(
            f'<li><a href="{e(s_["url"])}" target="_blank" rel="noopener">{e(s_["title"])}</a></li>' for s_ in d["sources"]) + "</ul>"
        secs.append(("sources", "Sources", src, "sources"))

    facts = [("Community", x["who"]), ("When", x["when"])]
    for key, lab in (("serves", "Serves"), ("hands_on", "Hands-on"), ("total", "Start to finish"), ("difficulty", "Difficulty")):
        if d.get(key): facts.append((lab, d[key]))
    facts_html = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in facts)
    wb = watch_block(media.get(sl))
    toc = ('<a href="#watch">Watch &amp; read</a>' if wb else "") + "".join(f'<a href="#{sid}">{e(t)}</a>' for sid, t, _, _ in secs)
    body = "".join(f'<section id="{sid}" class="sec {c}"><h2>{e(t)}</h2>{h}</section>' for sid, t, h, c in secs)
    note = f'<p class="note">{e(d["notes"])}</p>' if d.get("notes") else ""
    aka = f'<p class="aka">Also called: {e(", ".join(d["also_called"]))}</p>' if d.get("also_called") else ""
    prev_, next_ = D[k - 1], D[(k + 1) % len(D)]
    tags = "".join(f'<span class="chip">{e(t)}</span>' for t in x["tags"])

    html_ = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(x["n"])} · Aaba K Khane Ta?</title>
<link rel="stylesheet" href="../site.css">
</head>
<body>
<header class="recipe-head"><div class="wrap narrow">
  <a class="back" href="../index.html#{sl}">← All dishes · {e(sec_title[x["s"]])}</a>
  <h1>{e(x["n"])}</h1>
  <span class="np" lang="ne">{e(x["np"])}</span>
  <p class="tagline">{e(d.get("summary") or x["d"])}</p>
  {aka}
  <div class="chips">{tags}</div>
</div></header>
<main class="wrap narrow">
  <img class="hero" src="../{e(i["local"])}" alt="{e(x["n"])}">
  <p class="hero-credit">Photo: <a href="{e(i["page"])}" target="_blank" rel="noopener">{e(i["artist"] or "Wikimedia Commons")}</a>, {e(i["lic"])}, via Wikimedia Commons</p>
  <dl class="facts">{facts_html}</dl>
  {note}
  {wb}
  <nav class="toc">{toc}</nav>
  {body}
  <nav class="pager"><a class="btn" href="{slug(prev_["n"])}.html">← {e(prev_["n"])}</a><a class="btn" href="{slug(next_["n"])}.html">{e(next_["n"])} →</a></nav>
</main>
<footer><div class="wrap narrow"><p>Written from the sources listed above, in our own words. Recipes vary from home to home; this is one good way, not the only one. <a href="../index.html#thanks">Thanks and credits</a>.</p></div></footer>
<script>
{{
  document.querySelectorAll(".player").forEach(btn => btn.addEventListener("click", () => {{
    const id = btn.dataset.id, note = btn.closest(".vid").querySelector(".blocked");
    const f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0";
    f.title = btn.getAttribute("aria-label");
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    const box = document.createElement("div");
    box.className = "player"; box.appendChild(f);
    const blocked = ev => {{
      if (!/youtube/.test(ev.blockedURI || "")) return;
      box.replaceWith(btn); note.hidden = false;
      document.removeEventListener("securitypolicyviolation", blocked);
    }};
    document.addEventListener("securitypolicyviolation", blocked);
    btn.replaceWith(box);
  }}));
}}
{{
  const key = "akkt:{sl}";
  let got = [];
  try {{ got = JSON.parse(localStorage.getItem(key) || "[]"); }} catch (err) {{}}
  document.querySelectorAll(".shop input").forEach((b, n) => {{
    const li = b.closest("li");
    b.checked = got.includes(n); li.classList.toggle("got", b.checked);
    b.addEventListener("change", () => {{
      li.classList.toggle("got", b.checked);
      got = [...document.querySelectorAll(".shop input")].flatMap((c, m) => c.checked ? [m] : []);
      try {{ localStorage.setItem(key, JSON.stringify(got)); }} catch (err) {{}}
    }});
  }});
}}
</script>
</body>
</html>
'''
    open(os.path.join(ROOT, "dishes", sl + ".html"), "w").write(html_)

# thank-you credits at the tail of the home page
rows = []
chan, sites, photogs = set(), set(), set()
for x in D:
    sl_ = slug(x["n"]); i = img(x["f"]); m = media.get(sl_) or {}
    who = i["artist"] or "Wikimedia Commons"; photogs.add(who)
    parts = [f'Photo: <a href="{e(i["page"])}" target="_blank" rel="noopener">{e(who)}</a> ({e(i["lic"])})']
    v = m.get("video")
    if v:
        chan.add(v["channel"])
        parts.append(f'Video: <a href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">{e(v["channel"])}</a>')
    a = m.get("article")
    if a:
        sites.add(a["site"])
        parts.append(f'Article: <a href="{e(a["url"])}" target="_blank" rel="noopener">{e(a["site"])}</a>')
    rows.append(f'<li><a class="plain" href="dishes/{sl_}.html"><strong>{e(x["n"])}</strong></a> · ' + " · ".join(parts) + "</li>")
nsrc = sum(len(d.get("sources", [])) for d in details.values())
credits = f'''<section class="cat thanks" id="thanks"><h2>Thank you <span class="np" lang="ne">धन्यवाद</span></h2>
<p class="blurb">This site is a collection of other people's work. Thank you to the {len(photogs)} photographers who shared their pictures on Wikimedia Commons under free licences, the {len(chan)} YouTube cooks and channels whose videos we link and embed, and the writers and publications behind the {len(sites)} articles we recommend and the {nsrc} sources listed across the recipe pages. Thanks too to <a href="https://friendsgiving.codebycarson.com/" target="_blank" rel="noopener">Friendsgiving at Carson's</a>, whose page inspired this design, and to every Nepali home cook who keeps these dishes alive.</p>
<p class="blurb">Photos keep their original licences (CC BY, CC BY-SA, CC0); follow each link for the full licence and author. Videos and articles belong to their creators and are linked, not copied. Recipe text is written in our own words from the sources on each dish page. If you made something here and want a credit changed or removed, open an issue on <a href="https://github.com/thapakazi/aajakkhani" target="_blank" rel="noopener">GitHub</a>.</p>
<ul class="credits">{"".join(rows)}</ul></section>
'''
assert "</main>\n<footer>" in index
index = index.replace("</main>\n<footer>", credits + "</main>\n<footer>", 1)
# mark cards that have a video
for sl_, m in media.items():
    if m.get("video"):
        index = index.replace(f'href="dishes/{sl_}.html">How it\'s made →</a>',
                              f'href="dishes/{sl_}.html">How it\'s made →</a><a class="vidlink" href="dishes/{sl_}.html#watch">▶ Video</a>')
open(OUT, "w").write(index)
print("wrote", OUT, "+", len(D), "detail pages;", len(details), "with research;", sum(1 for m in media.values() if m.get("video")), "videos;", sum(1 for m in media.values() if m.get("article")), "articles")
if missing: print("no research yet:", ", ".join(missing))
