import json, html, sys, os, re

imgs = json.load(open(sys.argv[1]))
OUT = sys.argv[2]

def img(f):
    return imgs["File:" + f.replace("_", " ")]

# (id, title, community)
SECTIONS = [
    ("everyday", "Every day, every home", "घरको खाना",
     "What most Nepali kitchens cook on an ordinary day, from the hills to the Terai. Dal bhat twice a day is the rule; the rest rotates with the season."),
    ("newar", "Newar kitchens of the Kathmandu Valley", "नेवा: भोजन",
     "The Newar community has one of the richest food cultures in South Asia, built around feasts (bhoj), festivals and a calendar of special days. Buffalo meat, beaten rice and fermented lentils show up again and again."),
    ("mountain", "Thakali, Sherpa and the high mountains", "हिमाली भेग",
     "Where rice does not grow well, barley, buckwheat, millet, potatoes and yak dairy carry the meal. Thakali cooks from Mustang turned this into the set meal you now find along every highway."),
    ("kirat", "Rai and Limbu (Kirat) of the eastern hills", "किराँत",
     "The Kirat communities of eastern Nepal ferment, smoke and dry. Soybeans, millet and pork are at the centre, and millet beer is part of every gathering."),
    ("terai", "Tharu, Maithil and the Terai plains", "तराई / मधेस",
     "The flat, hot south shares a kitchen with northern India but keeps its own festivals. Rice flour, lentils, jaggery and river fish and snails define the Tharu and Madhesi table."),
    ("festival", "Festival days", "चाडपर्व",
     "Some dishes are tied to a day. Ask any Nepali when they last had sel roti and the answer is usually Tihar."),
    ("street", "Street food and snacks", "खाजा",
     "Khaja is the afternoon snack, and in towns it now means momo. These are what you queue for after school or work."),
]

D = [
 # everyday
 dict(s="everyday", n="Dal Bhat Tarkari", np="दाल भात तरकारी", f="Nepali_dal-bhat-tarkari.jpg",
      d="Steamed rice, a thin lentil soup and a seasonal vegetable curry, served with pickle (achar) and greens (saag). Eaten twice a day in most homes, and refilled until you say stop.",
      who="Everyone, nationwide", when="Morning and evening, daily", tags=["Vegetarian", "Daily"]),
 dict(s="everyday", n="Gundruk", np="गुन्द्रुक", f="Gundruk_NP.jpg",
      d="Leaves of mustard, radish or cauliflower, wilted, packed into a jar to ferment, then sun-dried. Cooked into a sour soup or mixed with onion and chilli as a side. Often called Nepal's national pickle.",
      who="Hill communities, now everywhere", when="Winter, stored all year", tags=["Vegetarian", "Fermented"]),
 dict(s="everyday", n="Dhindo", np="ढिंडो", f="Dhindo_by_Ganesh.jpeg",
      d="Buckwheat, millet or maize flour stirred into boiling water with a wooden paddle until it becomes a thick, smooth mass. Eaten by hand with gundruk soup, ghee and meat or lentil curry.",
      who="Hill and mountain villages", when="Daily where rice is scarce", tags=["Vegetarian", "Gluten-free"]),
 dict(s="everyday", n="Aloo Tama Bodi", np="आलु तामा बोडी", f="Aalu_Bodi_Tama_3.jpg",
      d="Potato, fermented bamboo shoot (tama) and black-eyed peas (bodi) in a sour, spicy curry. The sourness from the bamboo is what makes it.",
      who="Newar and hill homes", when="Any day, with rice", tags=["Vegetarian", "Fermented"]),
 dict(s="everyday", n="Sinki ko Jhol", np="सिन्कीको झोल", f="Sinki_ko_jhol_(Fermented_radish_soup).jpg",
      d="Radish taproots cut, fermented in a pit or jar, then sun-dried. Soaked and cooked into a sour soup that warms you up in the cold months.",
      who="Hill communities", when="Winter", tags=["Vegetarian", "Fermented"]),
 dict(s="everyday", n="Sukuti", np="सुकुटी", f="Sukuti.jpg",
      d="Strips of buffalo, goat or yak meat dried over smoke or in the sun. Fried with chilli, onion and tomato as sukuti sadeko, or ground into a spicy pickle.",
      who="Hill and mountain homes", when="Snack, with drinks", tags=["Meat", "Dried"]),

 # newar
 dict(s="newar", n="Samay Baji", np="समय बजी", f="Samaybaji.JPG",
      d="A ceremonial platter: beaten rice (baji), spiced grilled buffalo meat, a lentil patty, a boiled egg, black soybeans, ginger, potato salad and leafy greens. Every item has a ritual meaning.",
      who="Newar", when="Feasts, festivals, offerings", tags=["Meat", "Festival"]),
 dict(s="newar", n="Bara", np="बारा / वः", f="Bara – Traditional Newari Lentil Pancake of Nepal.jpg",
      d="A patty of ground black lentils fried in mustard oil until the edges crisp. Served plain, or with an egg or minced meat pressed on top.",
      who="Newar", when="Feasts and snack time", tags=["Vegetarian"]),
 dict(s="newar", n="Chatamari", np="चतांमरि", f="Meat_Chatamari.jpg",
      d="A thin rice-flour crepe cooked on one side in a covered pan, topped with minced meat, egg, onion and spices. Often nicknamed Newari pizza.",
      who="Newar", when="Festivals and snack time", tags=["Meat"]),
 dict(s="newar", n="Choila", np="छोयला", f="Chhwela.jpg",
      d="Buffalo meat grilled over a straw or wood flame, cubed, then dressed with mustard oil, garlic, ginger, chilli and a sizzling tempering of fenugreek.",
      who="Newar", when="Feasts, with aila (rice spirit)", tags=["Meat", "Spicy"]),
 dict(s="newar", n="Yomari", np="योमरि", f="Yomari_double.jpg",
      d="A steamed rice-flour dumpling shaped like a fig or a fish, filled with molasses (chaku) and sesame, or with sweet milk solids (khuwa).",
      who="Newar", when="Yomari Punhi, the December full moon", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="newar", n="Kwati", np="क्वाँटी", f="Kwati 1.jpg",
      d="A thick soup of nine kinds of sprouted beans, cooked with spices and often goat meat. Eaten to recover from the wet, tiring rice-planting season.",
      who="Newar, now hill homes too", when="Janai Purnima (Gun Punhi), August", tags=["Vegetarian", "Festival"]),
 dict(s="newar", n="Juju Dhau", np="जुजु धौ", f="Juju Dhau.jpg",
      d="The king of curds: rich, sweet buffalo-milk yogurt set in clay pots, which soak up the whey and leave it thick. The best is said to come from Bhaktapur.",
      who="Newar, Bhaktapur", when="Celebrations, any day", tags=["Vegetarian", "Sweet"]),
 dict(s="newar", n="Lakhamari", np="लाखामरि", f="Lakha_Mari_.jpeg",
      d="A large, crisp, lattice-shaped sweet bread of rice flour and black lentils, fried and glazed with sugar. Carried by the basket to a bride's family.",
      who="Newar", when="Weddings, Tihar", tags=["Vegetarian", "Sweet", "Festival"]),

 # mountain
 dict(s="mountain", n="Thakali Khana Set", np="थकाली खाना", f="Thakali Khana.jpg",
      d="A set meal of rice or buckwheat dhindo, black lentils tempered with jimbu (a Himalayan herb), gundruk, pickles, ghee and mutton or chicken curry, served on a bronze plate.",
      who="Thakali of Mustang, now in every town", when="Lunch and dinner", tags=["Meat"]),
 dict(s="mountain", n="Thukpa", np="थुक्पा", f="Thukpa,_Tibetan_noodle_in_Osaka,_Japan.jpg",
      d="A hot noodle soup with vegetables and meat in a garlicky, chilli-spiked broth. The flat hand-pulled version is called thenthuk.",
      who="Sherpa, Tamang, Tibetan-Nepali", when="Cold evenings", tags=["Meat"]),
 dict(s="mountain", n="Tsampa", np="साम्पा", f="Tsang.jpg",
      d="Roasted barley flour, mixed with butter tea and kneaded by hand into a dough. The staple of the high Himalaya, and easy to carry on long walks.",
      who="Sherpa and high-Himalayan communities", when="Daily", tags=["Vegetarian"]),
 dict(s="mountain", n="Khapse", np="खाप्से", f="Khapse, a popular Lhosar delicacy.jpg",
      d="Fried, crunchy biscuits made from flour, butter and sugar, twisted or folded into shapes and piled high on the altar and the table.",
      who="Sherpa, Tamang, Gurung", when="Lhosar (new year)", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="mountain", n="Chhurpi", np="छुर्पी", f="Chhurpi_Nep.jpg",
      d="Hard, smoked cheese from yak or cow milk that you chew for an hour or more. The soft kind is cooked into curries and pickles.",
      who="Himalayan and eastern hill communities", when="Snack, all year", tags=["Vegetarian", "Dairy"]),

 # kirat
 dict(s="kirat", n="Kinema", np="किनेमा", f="Original_Kinema-nepal.jpg",
      d="Soybeans boiled, wrapped in leaves and left to ferment for a few days until sticky and strong-smelling. Fried with onion, tomato and chilli into a curry.",
      who="Limbu, eastern hills", when="Daily, with rice", tags=["Vegetarian", "Fermented"]),
 dict(s="kirat", n="Wachipa", np="वाचिप्पा", f="Wachipa.jpg",
      d="Rice cooked with minced chicken and the ground ash of the bird's burnt feathers, which gives it a dark colour and a smoky, slightly bitter taste.",
      who="Rai", when="Special occasions and rituals", tags=["Meat"]),
 dict(s="kirat", n="Tongba", np="तोङ्बा", f="ChangeDrink.JPG",
      d="Fermented millet packed into a wooden or bamboo vessel. Hot water is poured over and you sip the warm, mild beer through a bamboo straw, topping up as you go.",
      who="Limbu, eastern hills", when="Gatherings and cold nights", tags=["Drink", "Fermented"]),

 # terai
 dict(s="terai", n="Dhikri", np="ढिक्री", f="Dhikri_Tharu_Food.jpg",
      d="Rice-flour dough shaped into rolls, spirals or small figures and steamed. Eaten with a spicy chutney or curry.",
      who="Tharu", when="Maghi (January) and other festivals", tags=["Vegetarian", "Festival"]),
 dict(s="terai", n="Ghonghi", np="घोंघी", f="Ghogi.jpg",
      d="Freshwater snails gathered from rice fields and ponds, cleaned and cooked in a spicy curry. You suck the meat out of the shell.",
      who="Tharu", when="Monsoon and autumn", tags=["Meat", "Spicy"]),
 dict(s="terai", n="Bagiya", np="बगिया", f="Bagiya.jpg",
      d="A steamed rice-flour dumpling, pointed at both ends, filled with molasses and sesame or with spiced lentils.",
      who="Tharu and Maithil", when="Winter festivals", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="terai", n="Litti Chokha", np="लिट्टी चोखा", f="Litti_Chokha_2.jpg",
      d="Wheat-dough balls stuffed with spiced roasted gram flour (sattu), baked over coals, dipped in ghee and eaten with chokha, a mash of roasted aubergine, potato and tomato.",
      who="Bhojpuri and Madhesi homes", when="Any day", tags=["Vegetarian"]),
 dict(s="terai", n="Dahi Chiura", np="दही चिउरा", f="Dahi Chiura 2.jpg",
      d="Beaten rice soaked in yogurt, sweetened with sugar or jaggery and sometimes mango or banana. Cool and quick on a hot day.",
      who="Terai homes, and hill farmers on Asar 15", when="Makar Sankranti, Asar 15 (rice-planting day)", tags=["Vegetarian", "Festival"]),
 dict(s="terai", n="Thekua", np="ठेकुवा", f="Thekua_-_Chhath_Festival_-_Kolkata_2013-11-09_4316.JPG",
      d="Wheat flour, jaggery and ghee pressed into a carved mould and deep-fried into a hard, sweet biscuit. The main offering to the setting and rising sun.",
      who="Maithil and Bhojpuri", when="Chhath (autumn)", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="terai", n="Malpua", np="मालपुवा", f="Malpoa_pitha.jpg",
      d="A thick, soft pancake of flour, milk and banana or fennel, fried and soaked in sugar syrup.",
      who="Maithil, now hill homes too", when="Holi, weddings", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="terai", n="Tilkut", np="तिलकुट", f="Tilkut_Sweet.jpg",
      d="Toasted sesame seeds pounded with jaggery into crisp, nutty discs. Sesame is said to keep you warm through the coldest month.",
      who="Maithil, Terai", when="Makar / Maghe Sankranti (January)", tags=["Vegetarian", "Sweet", "Festival"]),

 # festival
 dict(s="festival", n="Sel Roti", np="सेल रोटी", f="Sel_Roti.jpg",
      d="A ring of fermented rice-flour batter, sweetened and poured by hand into hot oil. Crisp outside, soft inside, and made by the hundred.",
      who="Hill communities, Brahmin-Chhetri homes especially", when="Tihar (Diwali), weddings", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="festival", n="Anarsa", np="अनरसा", f="Anarsa.jpg",
      d="Soaked, ground rice mixed with sugar, rolled in sesame or poppy seeds and fried. One of the sweets set out for the Laxmi puja.",
      who="Hill and Terai homes", when="Tihar", tags=["Vegetarian", "Sweet", "Festival"]),
 dict(s="festival", n="Kheer", np="खीर", f="Kheer.jpg",
      d="Rice slowly cooked in milk with sugar, cardamom, cashews and raisins. On Shrawan 15 the whole country eats kheer; it is also the sweet at most feasts.",
      who="Everyone", when="Shrawan 15 (Kheer Khane Din), feasts", tags=["Vegetarian", "Sweet", "Festival"]),

 # street
 dict(s="street", n="Momo", np="म:म:", f="Momo_nepal.jpg",
      d="Steamed dumplings stuffed with buffalo, chicken, pork or vegetables, served with a tomato-sesame achar. Also fried, in soup (jhol momo) or in chilli sauce (C-momo).",
      who="Everyone, Newar and Himalayan in origin", when="Any time, always", tags=["Meat", "Street"]),
 dict(s="street", n="Sekuwa", np="सेकुवा", f="Sekuwa.jpg",
      d="Goat, pork or chicken marinated in spices and roasted on skewers over a wood fire. Dharan in the east is famous for it.",
      who="Everyone, Dharan especially", when="Evenings", tags=["Meat", "Street"]),
 dict(s="street", n="Panipuri", np="पानीपुरी", f="Pani_Puri1.JPG",
      d="Hollow, crisp puris filled with spiced potato and dunked in sour, spicy tamarind water. Eaten in one bite, one after another.",
      who="Everyone, from the Terai to Kathmandu", when="Afternoon", tags=["Vegetarian", "Street", "Spicy"]),
 dict(s="street", n="Laphing", np="लाफिङ", f="Laphing.jpg",
      d="Cold, slippery mung-bean or wheat-starch noodles in a sour, garlicky chilli sauce. A Tibetan dish, sold from carts around Boudha.",
      who="Tibetan-Nepali, Kathmandu", when="Afternoon", tags=["Vegetarian", "Street", "Spicy"]),
]

def slug(n):
    return "".join(c.lower() if c.isalnum() else "-" for c in n).strip("-")

e = html.escape
TAGS = ["Vegetarian", "Meat", "Sweet", "Fermented", "Festival", "Street"]

def card(x):
    i = img(x["f"])
    tags = "".join(f'<span class="chip">{e(t)}</span>' for t in x["tags"])
    return f'''<article class="dish" id="{slug(x["n"])}" data-tags="{e(" ".join(x["tags"]))}">
  <a class="photo" href="dishes/{slug(x["n"])}.html"><img loading="lazy" src="{e(i["local"])}" alt="{e(x["n"])}" referrerpolicy="no-referrer"></a>
  <div class="dish-body">
    <h3><a href="dishes/{slug(x["n"])}.html">{e(x["n"])}</a> <span class="np" lang="ne">{e(x["np"])}</span></h3>
    <p>{e(x["d"])}</p>
    <div class="times"><span><b>Who</b>{e(x["who"])}</span><span><b>When</b>{e(x["when"])}</span></div>
    <div class="chips">{tags}</div>
    <div class="card-foot"><a class="btn" href="dishes/{slug(x["n"])}.html">How it's made →</a></div>
    <p class="credit">Photo: <a href="{e(i["page"])}" target="_blank" rel="noopener">{e(i["artist"] or "Wikimedia Commons")}</a>, {e(i["lic"])}</p>
  </div>
</article>'''

glance = []
secs = []
for sid, title, np_, blurb in SECTIONS:
    items = [x for x in D if x["s"] == sid]
    links = ", ".join(f'<a href="#{slug(x["n"])}">{e(x["n"])}</a>' for x in items)
    glance.append(f'<li><strong><a class="plain" href="#{sid}">{e(title)}</a></strong>: {links}</li>')
    secs.append(f'''<section class="cat" id="{sid}"><h2>{e(title)} <span class="np" lang="ne">{e(np_)}</span></h2>
<p class="blurb">{e(blurb)}</p>
<div class="grid">
{chr(10).join(card(x) for x in items)}
</div></section>''')

filters = '<button class="btn filt on" data-f="">All</button>' + "".join(
    f'<button class="btn filt" data-f="{t}">{t}</button>' for t in TAGS)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aaba K Khane Ta?</title>
<style>
:root {{ --bg:#faf6ef; --surface:#fff; --ink:#2a211a; --muted:#6f6257; --line:#e6dccd; --accent:#a8431c; --accent-ink:#fff; --soft:#f1e8da; --good:#2f6b3c; --good-bg:#e2f0e2; }}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme=light]) {{ --bg:#1a1512; --surface:#251e19; --ink:#f1e8dd; --muted:#b3a597; --line:#3a302a; --accent:#e8824f; --accent-ink:#1a1512; --soft:#30271f; --good:#8fd29b; --good-bg:#1e3524; }}
}}
:root[data-theme=dark] {{ --bg:#1a1512; --surface:#251e19; --ink:#f1e8dd; --muted:#b3a597; --line:#3a302a; --accent:#e8824f; --accent-ink:#1a1512; --soft:#30271f; --good:#8fd29b; --good-bg:#1e3524; }}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; scroll-padding-top:16px; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; }}
h1,h2,h3 {{ font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif; font-weight:600; line-height:1.2; text-wrap:balance; }}
a {{ color:var(--accent); }}
a.plain {{ color:inherit; text-decoration:none; }}
.wrap {{ max-width:1180px; margin:0 auto; padding:0 18px; }}
header.top {{ padding:44px 0 8px; }}
header.top h1 {{ font-size:clamp(2rem,6vw,3rem); margin:0 0 10px; }}
header.top h1 .np {{ font-size:.55em; }}
.np {{ font-family:"Kohinoor Devanagari","Noto Sans Devanagari","Mukta",sans-serif; font-weight:400; color:var(--muted); font-size:.8em; white-space:nowrap; }}
.event {{ display:flex; flex-wrap:wrap; gap:10px 28px; margin:0 0 16px; padding:12px 16px; background:var(--surface); border-left:4px solid var(--accent); border-radius:10px; max-width:60ch; }}
.event dt {{ font-size:.72rem; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }}
.event dd {{ margin:2px 0 0; font-size:1.1rem; font-weight:600; }}
.lede {{ font-size:1.1rem; max-width:60ch; margin:0 0 10px; }}
.status {{ color:var(--muted); margin:0; min-height:1.6em; }}
.btn {{ display:inline-block; font:inherit; font-size:.95rem; font-weight:600; text-decoration:none; cursor:pointer; padding:9px 16px; border-radius:9px; border:1px solid var(--line); background:var(--surface); color:var(--ink); }}
.btn.primary {{ background:var(--accent); border-color:var(--accent); color:var(--accent-ink); }}
.btn.big {{ font-size:1.05rem; padding:12px 20px; }}
.filters {{ display:flex; flex-wrap:wrap; gap:8px; margin:14px 0 10px; }}
.filt {{ font-size:.85rem; padding:6px 13px; border-radius:999px; }}
.filt.on {{ background:var(--ink); color:var(--bg); border-color:var(--ink); }}
section.cat {{ padding-top:30px; }}
section.cat > h2 {{ font-size:1.6rem; margin:0 0 6px; padding-bottom:8px; border-bottom:1px solid var(--line); }}
.blurb {{ color:var(--muted); max-width:70ch; margin:0 0 16px; font-size:.97rem; }}
ul.everyone {{ list-style:none; margin:0; padding:0; max-width:80ch; }}
ul.everyone li {{ padding:8px 12px; border-radius:9px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(290px,1fr)); gap:18px; }}
.dish {{ background:var(--surface); border:1px solid var(--line); border-radius:14px; overflow:hidden; display:flex; flex-direction:column; transition:box-shadow .3s, border-color .3s; }}
.fab {{ display:none; position:fixed; right:16px; bottom:calc(16px + env(safe-area-inset-bottom,0px)); z-index:20; width:60px; height:60px; border-radius:50%; border:0; background:var(--accent); color:var(--accent-ink); font-size:30px; line-height:1; box-shadow:0 6px 18px rgba(0,0,0,.35); cursor:pointer; }}
@media (max-width:720px) {{ .fab {{ display:grid; place-items:center; }} }}
dialog.roll {{ border:1px solid var(--line); border-radius:18px; background:var(--surface); color:var(--ink); padding:0; width:min(440px,94vw); max-height:92vh; overflow:auto; }}
dialog.roll::backdrop {{ background:rgba(20,12,6,.6); }}
@media (max-width:720px) {{ dialog.roll {{ width:100vw; max-width:100vw; margin:auto 0 0; border-radius:18px 18px 0 0; border-bottom:0; padding-bottom:env(safe-area-inset-bottom,0px); }} }}
.roll-head {{ display:flex; justify-content:space-between; align-items:center; padding:12px 16px 0; }}
.roll-head .count {{ font-size:.85rem; color:var(--muted); font-weight:600; }}
.roll-x {{ font:inherit; font-size:1.5rem; line-height:1; background:none; border:0; color:var(--muted); cursor:pointer; width:44px; height:44px; }}
.roll-dish {{ padding:6px 16px 4px; }}
.roll-dish img {{ width:100%; aspect-ratio:16/10; object-fit:cover; border-radius:12px; display:block; background:var(--soft); }}
.roll-dish h2 {{ margin:12px 0 2px; font-size:1.5rem; }}
.roll-dish p {{ margin:6px 0 0; color:var(--muted); font-size:.93rem; line-height:1.45; }}
.roll-actions {{ display:flex; gap:10px; align-items:center; padding:14px 16px 16px; flex-wrap:wrap; }}
.die {{ width:64px; height:64px; border-radius:16px; border:1px solid var(--line); background:var(--soft); font-size:36px; line-height:1; cursor:pointer; display:grid; place-items:center; }}
.die:disabled {{ opacity:.4; cursor:default; }}
.die.spin {{ animation:spin .6s ease-out; }}
@keyframes spin {{ 0% {{ transform:rotate(0) scale(1); }} 50% {{ transform:rotate(360deg) scale(1.2); }} 100% {{ transform:rotate(720deg) scale(1); }} }}
@media (prefers-reduced-motion:reduce) {{ .die.spin {{ animation:none; }} }}
.roll-actions .hint {{ font-size:.85rem; color:var(--muted); flex:1; min-width:120px; }}
.roll-done {{ margin:0 16px 16px; padding:12px 14px; border-radius:12px; background:var(--soft); }}
.roll-done p {{ margin:0 0 8px; font-weight:600; }}
.roll-done ul {{ list-style:none; margin:0; padding:0; display:flex; flex-wrap:wrap; gap:8px; }}
.roll-done a {{ display:inline-block; padding:8px 12px; border-radius:999px; background:var(--surface); border:1px solid var(--line); color:var(--ink); text-decoration:none; font-size:.9rem; font-weight:600; }}
.dish.pick {{ border-color:var(--accent); box-shadow:0 0 0 3px var(--accent); }}
.dish[hidden] {{ display:none; }}
.dish .photo {{ display:block; aspect-ratio:16/10; background:var(--soft); overflow:hidden; }}
.dish .photo img {{ width:100%; height:100%; object-fit:cover; display:block; transition:transform .4s; }}
.dish .photo:hover img {{ transform:scale(1.04); }}
.dish-body {{ padding:14px 16px 16px; display:flex; flex-direction:column; gap:9px; flex:1; }}
.dish h3 {{ margin:0; font-size:1.2rem; }}
.dish h3 a {{ color:inherit; text-decoration:none; }}
.dish p {{ margin:0; font-size:.93rem; color:var(--muted); line-height:1.45; }}
.times {{ display:flex; flex-direction:column; gap:2px; font-size:.85rem; color:var(--muted); }}
.times b {{ font-weight:600; text-transform:uppercase; letter-spacing:.04em; font-size:.7rem; margin-right:6px; }}
.chips {{ display:flex; flex-wrap:wrap; gap:6px; }}
.chip {{ font-size:.78rem; padding:2px 9px; border-radius:999px; background:var(--soft); color:var(--muted); white-space:nowrap; }}
.card-foot {{ margin-top:auto; padding-top:6px; display:flex; flex-wrap:wrap; gap:8px 14px; align-items:center; }}
.vidlink {{ font-size:.88rem; font-weight:600; text-decoration:none; }}
.dish p.credit {{ font-size:.72rem; opacity:.8; }}
.dish p.credit a {{ color:inherit; }}
.empty {{ color:var(--muted); }}
footer {{ color:var(--muted); font-size:.85rem; padding:48px 0 32px; }}
</style>
</head>
<body>
<header class="top"><div class="wrap">
  <h1>Aaba K Khane Ta? <span class="np" lang="ne">अब के खाने त?</span></h1>
  <dl class="event"><div><dt>Dishes</dt><dd>{len(D)}</dd></div><div><dt>Food cultures</dt><dd>{len(SECTIONS) - 2}, plus festivals and street food</dd></div></dl>
  <p class="lede">"So, what do we eat now?" gets asked in every Nepali kitchen. Nepal has more than 120 ethnic groups, and each one answers it a little differently: the Newar with feasts of beaten rice and buffalo, the Thakali with buckwheat and black lentils, the Limbu with fermented soybeans and millet beer, the Tharu with rice-flour dumplings and river snails.</p>
  <p class="lede">This page lists the dishes cooked in Nepali homes, grouped by the community they come from, with who makes them and when.</p>
  <p><button class="btn primary big" id="pick">🎲 Aaba k khane ta? Roll for a dish</button></p>
  <div class="filters" role="group" aria-label="Filter dishes">{filters}</div>
  <p class="status" id="status"></p>
</div></header>
<main class="wrap">
<section class="cat" id="glance"><h2>Who cooks what</h2>
<ul class="everyone">{"".join(glance)}</ul></section>
{chr(10).join(secs)}
</main>
<footer><div class="wrap">
  <p>Photos from <a href="https://commons.wikimedia.org/">Wikimedia Commons</a>; each card credits its photographer and licence, and the photo links to the original file. Many dishes are shared across communities; the grouping shows where a dish is most closely associated, not who owns it.</p>
</div></footer>
<button class="fab" id="fab" type="button" aria-label="Aaba k khane ta? Roll the dice for a dish">🎲</button>
<dialog class="roll" id="roll" aria-labelledby="roll-name">
  <div class="roll-head"><span class="count" id="roll-count"></span><button class="roll-x" type="button" id="roll-close" aria-label="Close">×</button></div>
  <div class="roll-dish"><a id="roll-link"><img id="roll-img" alt=""></a><h2 id="roll-name"></h2><span class="np" lang="ne" id="roll-np"></span><p id="roll-desc"></p></div>
  <div class="roll-actions"><button class="die" type="button" id="roll-die" aria-label="Roll again">🎲</button><span class="hint" id="roll-hint">Not feeling it? Roll again.</span><a class="btn primary" id="roll-go">How it's made →</a></div>
  <div class="roll-done" id="roll-done" hidden><p>Pugyo! That's 5 rolls. Aba euta roja — just pick one:</p><ul id="roll-list"></ul></div>
</dialog>
<script>
const cards=[...document.querySelectorAll('.dish')], status=document.getElementById('status');
let filter='';
function apply(){{
  let n=0;
  cards.forEach(c=>{{const ok=!filter||c.dataset.tags.split(' ').includes(filter);c.hidden=!ok;if(ok)n++;}});
  document.querySelectorAll('section.cat[id]:not(#glance):not(#thanks)').forEach(s=>{{s.hidden=!s.querySelector('.dish:not([hidden])');}});
  status.textContent=filter?`${{n}} ${{filter.toLowerCase()}} dishes shown.`:`${{n}} dishes from across Nepal.`;
}}
document.querySelectorAll('.filt').forEach(b=>b.onclick=()=>{{
  document.querySelectorAll('.filt').forEach(x=>x.classList.toggle('on',x===b));filter=b.dataset.f;apply();}});
const MAX=5, dlg=document.getElementById('roll'), die=document.getElementById('roll-die');
let rolled=[];
const $=id=>document.getElementById(id);
function show(c){{
  const name=c.querySelector('h3 a').textContent.trim(), href=c.querySelector('h3 a').getAttribute('href');
  $('roll-img').src=c.querySelector('.photo img').getAttribute('src');
  $('roll-name').textContent=name; $('roll-np').textContent=c.querySelector('h3 .np').textContent;
  $('roll-desc').textContent=c.querySelector('.dish-body > p').textContent;
  $('roll-link').href=href; $('roll-go').href=href;
  cards.forEach(x=>x.classList.remove('pick')); c.classList.add('pick');
  status.textContent=`Tonight: ${{name}}.`;
}}
function render(){{
  const left=MAX-rolled.length;
  $('roll-count').textContent=`Roll ${{rolled.length}} of ${{MAX}}`;
  die.disabled=left<=0;
  $('roll-hint').textContent=left>0?`Not feeling it? Roll again (${{left}} left).`:'No rolls left.';
  $('roll-done').hidden=left>0;
  if(left<=0) $('roll-list').innerHTML=rolled.map(c=>{{const a=c.querySelector('h3 a');return `<li><a href="${{a.getAttribute('href')}}">${{a.textContent.trim()}}</a></li>`;}}).join('');
  if(left<=0) requestAnimationFrame(()=>$('roll-done').scrollIntoView({{block:'nearest'}}));
}}
function roll(){{
  if(rolled.length>=MAX) return;
  let pool=cards.filter(c=>!c.hidden&&!rolled.includes(c));
  if(!pool.length) pool=cards.filter(c=>!rolled.includes(c));
  const c=pool[Math.floor(Math.random()*pool.length)];
  rolled.push(c); show(c); render();
  die.classList.remove('spin'); void die.offsetWidth; die.classList.add('spin');
}}
function open_(){{
  if(!dlg.open){{ if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open',''); }}
  if(!rolled.length) roll(); else {{ show(rolled[rolled.length-1]); render(); }}
}}
$('pick').onclick=open_; $('fab').onclick=open_; die.onclick=roll;
$('roll-close').onclick=()=>dlg.close();
dlg.addEventListener('click',ev=>{{ if(ev.target===dlg) dlg.close(); }});
apply();
</script>
</body>
</html>
'''
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages.py")).read())
