# Aaba K Khane Ta? — Spec

"Aaba k khane ta?" (अब के खाने त?) is Nepali for "So, what do we eat now?"

This file explains what we are building, how it is built, and how to keep working on it.
It is written for a person or an AI agent picking up the work with no other context.

## 1. What it is

A small static website that lists dishes cooked in Nepali homes, grouped by the
community (culture) they come from. Each dish has:

- a card on the home page (photo, Nepali name, short description, who makes it, when, tags)
- its own detail page: what it is, where it comes from, a shopping list, numbered steps,
  what "right" looks like, tips and swaps, variations, what to serve it with, and sources.
- one embedded YouTube video (for people who prefer to watch) and one recommended article.

Audience: Nepalis abroad, their friends, and anyone curious about Nepali food. Many readers
are first-time cooks, so detail pages are written like a guide for a beginner.

Goal: show that Nepali food is much more than dal bhat and momo, and that each community
(Newar, Thakali, Sherpa, Rai, Limbu, Tharu, Maithil and others) has its own kitchen.

## 2. Design

The look is based on https://friendsgiving.codebycarson.com/index.html (and its recipe pages,
e.g. `/recipes/main-ihr-smothered-turkey.html`). Keep this look unless the owner asks for a change.

- Warm cream background, dark brown text, a rust accent colour. Has a dark mode
  (follows the system setting and the `data-theme="dark|light"` attribute on `<html>`).
- Serif headings (Iowan Old Style / Palatino / Georgia), system sans-serif body text.
- Home page: title, a short intro, a "Roll for a dish" dice button (see "Dice" below), filter
  buttons (Vegetarian, Meat, Sweet, Fermented, Festival, Street), a "Who cooks what" list
  linking to every dish, then one section per community with a grid of cards.
- Cards: 16:10 photo on top, title + Devanagari name, description, Who / When, tag chips,
  a "How it's made →" button, and a photo credit line.
- Detail page: back link, title, Devanagari name, one-line summary, "also called" names,
  large photo with credit, a facts grid (community, when, serves, hands-on, start to finish,
  difficulty), an optional note box, a "Watch & read" block (one YouTube video + one article,
  see part 7b), section pills, then the sections listed in part 1.
  Shopping list items are checkboxes, remembered per dish in `localStorage`.
  Steps have numbered circles. A "What right looks like" box is green. Prev/next links at the bottom.
- Must work on a phone (one column) and in a narrow side panel.
- Dice: the header button (and, on screens 720px wide or less, a floating 🎲 button pinned
  bottom-right) opens a popup (a bottom sheet on phones) with a random dish: photo, names,
  description and a "How it's made" link. The 🎲 in the popup rolls again. Only 5 rolls per page
  visit, no repeats, picked from the dishes the current filter shows. After the 5th roll the dice
  is disabled and the popup says "Pugyo! That's 5 rolls. Aba euta roja — just pick one:" with
  the 5 rolled dishes as links. Reloading the page resets it.

## 3. Communities and dishes (37)

| Section id | Section | Dishes |
|---|---|---|
| everyday | Every day, every home | Dal Bhat Tarkari, Gundruk, Dhindo, Aloo Tama Bodi, Sinki ko Jhol, Sukuti |
| newar | Newar kitchens of the Kathmandu Valley | Samay Baji, Bara, Chatamari, Choila, Yomari, Kwati, Juju Dhau, Lakhamari |
| mountain | Thakali, Sherpa and the high mountains | Thakali Khana Set, Thukpa, Tsampa, Khapse, Chhurpi |
| kirat | Rai and Limbu (Kirat) of the eastern hills | Kinema, Wachipa, Tongba |
| terai | Tharu, Maithil and the Terai plains | Dhikri, Ghonghi, Bagiya, Litti Chokha, Dahi Chiura, Thekua, Malpua, Tilkut |
| festival | Festival days | Sel Roti, Anarsa, Kheer |
| street | Street food and snacks | Momo, Sekuwa, Panipuri, Laphing |

Many dishes are shared across communities. The grouping shows where a dish is most closely
associated, not who owns it. The footer says this; keep it.

## 4. Files

```
index.html            GENERATED home page. Do not edit by hand.
site.css              GENERATED shared stylesheet (home + detail pages).
dishes/<slug>.html    GENERATED detail page, one per dish.
images/<name>.jpg     Dish photos, downloaded from Wikimedia Commons (about 900px wide).
images/video/<id>.jpg YouTube thumbnails for the video player (made by build/thumbs.sh).
build/gen.py          Source of truth for the home page: section list (SECTIONS),
                      dish list (D), card HTML, home page HTML and CSS. Runs pages.py at the end.
build/pages.py        Splits the CSS out to site.css and writes every dishes/<slug>.html.
build/images.json     Per photo: Commons file page URL, author, licence, local path.
build/details/*.json  Research for detail pages, one array of dish objects per file.
build/RESEARCH_BRIEF.md  The exact brief given to research agents, including the JSON schema.
build/media/*.json    One video + one article per dish (slug, article{}, video{}).
build/MEDIA_BRIEF.md  The brief given to agents that found the videos and articles.
build/thumbs.sh       Downloads missing video thumbnails into images/video/.
.claude/launch.json   Local preview server (python http.server on port 8765).
SPEC.md               This file.
```

The slug comes from the dish name: lowercase, with every non-letter/digit turned into `-`
(e.g. "Dal Bhat Tarkari" → `dal-bhat-tarkari`). The slug links the card, the detail page and the
research JSON together, so it must match exactly.

## 5. How to build and preview

```bash
build/thumbs.sh
python3 build/gen.py build/images.json index.html
```

`thumbs.sh` only fetches thumbnails that are missing. `gen.py` rewrites `index.html`, `site.css` and all `dishes/*.html`. It prints which dishes have no
research yet (those pages still get built, with only the basic card info).

To preview, serve the folder over HTTP, because detail pages load `../site.css` and
`../images/...`, which a file:// preview may not resolve:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open http://localhost:8765.

## 6. Data

### Dish entry (in `D`, build/gen.py)

```python
dict(s="newar",               # section id
     n="Yomari",              # English name (makes the slug)
     np="योमरि",               # Devanagari name
     f="Yomari_double.jpg",   # Commons file name; must exist in build/images.json
     d="Short card description, 1-2 sentences.",
     who="Newar",             # community / who cooks it
     when="Yomari Punhi, the December full moon",
     tags=["Vegetarian", "Sweet", "Festival"])  # filters use these words exactly
```

Filter tags in use: Vegetarian, Meat, Sweet, Fermented, Festival, Street. Other tags such as
Spicy, Dried, Dairy, Drink, Daily and Gluten-free show as chips but have no filter button.

### Detail research (build/details/*.json)

Each file holds one JSON array. The schema is in `build/RESEARCH_BRIEF.md`. Keys: slug, name,
also_called, summary, about[], culture[], serves, hands_on, total, difficulty,
ingredients[{group, items[]}], steps[], looks_right[], tips[], variations[], serve_with[],
notes, sources[{title, url}]. Missing or empty keys are skipped on the page.

## 7. Content rules

- Write in plain, simple English. Short sentences. No marketing language.
- Write in your own words. Never copy recipe text or paragraphs from a source. Facts and
  quantities can be restated; prose cannot.
- Every detail page lists the sources it was written from. Only cite pages that were actually opened.
- Do not invent facts. If a fact is uncertain, leave it out or say so in `notes`.
- Quantities: US units first, with metric in brackets.
- If a dish is not usually cooked at home (tongba, chhurpi, juju dhau), still give a home
  method if one exists, and say plainly in `notes` how it is normally made or bought.
- Respect the communities: name them correctly, and do not rank them.

## 7b. Video and article rules

- Each dish gets one YouTube video and one article, stored in `build/media/*.json`:
  `{"slug", "article": {title, site, url, why}, "video": {id, title, channel, lang, why}}`.
  Either may be `null`; the page then skips it.
- Prefer videos that show the dish being made, by home cooks or Nepali channels. Mark the
  language (`lang`), because many good videos are in Nepali or Hindi.
- Prefer articles from Nepali publications or writers. Not Wikipedia (already in sources).
- Always verify a video with YouTube oEmbed
  (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json`).
  A JSON reply means it exists and allows embedding. Never guess an ID. Re-run this check before
  each publish: videos get deleted.
- The player is click-to-play: it shows the local thumbnail and only loads the
  `youtube-nocookie.com` embed when clicked. If the host blocks iframes (the claude.ai artifact
  does, by its content security policy), the script catches the `securitypolicyviolation` event,
  puts the thumbnail back and shows a note. The "Watch on YouTube" link always works.
  On a normal web host (GitHub Pages, Netlify, any server) the video plays on the page.
- The home page ends with a "Thank you" section (`#thanks`, built in pages.py) crediting every
  photo (author + licence), video (channel) and article (site), plus the design inspiration.
  Every detail page footer links to it. Keep it in sync: it is generated, so it updates itself.
- Home cards with a video show a "▶ Video" link to the detail page's `#watch` block.
- Nobody has watched the videos end to end yet; they were picked from titles, channels and
  the oEmbed check. Weakest picks: thukpa (Indian channel, Tibetan style), tsampa and khapse
  (Tibetan sources), sekuwa (not Dharan style), tilkut and litti chokha (Bihar/Indian),
  malpua article (Indian blog), lakhamari article (2012 blog).

## 8. Photo rules

- Use only freely licensed photos from Wikimedia Commons (CC BY, CC BY-SA, CC0).
- Every photo must show its author and licence, and link to its Commons file page.
  This happens automatically from `build/images.json`; do not remove the credit lines.
- Download a thumbnail (about 900px wide) into `images/`. Do not hotlink: the published
  artifact cannot load remote images.
- Wikimedia rate-limits full-size downloads (HTTP 429). Use standard thumbnail URLs
  (`.../thumb/x/xy/File.jpg/960px-File.jpg`, or 500px/250px for small originals), send a
  descriptive User-Agent, and wait between requests.
- Check that the photo really shows the dish as it is served, not a market stall or a display.

## 9. How to add a dish

1. Find a Commons photo. Get its URL, author and licence from the Commons API
   (`prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=900`) and add an entry to
   `build/images.json`, keyed `"File:<name with spaces>"`, with keys thumb, page, artist, lic, local.
2. Download the thumbnail to `images/` (the `local` path).
3. Add a `dict(...)` to `D` in `build/gen.py`, in the right section.
4. Research it using `build/RESEARCH_BRIEF.md` and add the object to a file in `build/details/`
   (any file; a new one is fine).
5. Rebuild, preview, check the card and the detail page, then publish (part 10).

To add a whole community, add a tuple to `SECTIONS` in gen.py (id, title, Devanagari title, blurb).

## 10. Publishing

The site is published in two places.

**GitHub Pages (main public site):** https://thapakazi.github.io/aajakkhani/
- Repo: https://github.com/thapakazi/aajakkhani (public; Pages serves the `main` branch root).
- To update: rebuild, commit, `git push`. Pages redeploys in about a minute.
- `.nojekyll` is there so GitHub serves files as-is.
- Videos play inline here.

**claude.ai artifact (private copy):**

- URL: https://claude.ai/artifact/6bsHc8sFrnG35hEf7XsqRP
- slug: `2d5bf8b5-5f48-4530-b080-a7d44395d7b6`
- Published from files (`publish_files`): `index.html`, `site.css`, `dishes/*.html`, `images/*.jpg`,
  `images/video/*.jpg`.
  Do not publish `build/`, `SPEC.md` or `.claude/`.
- To republish, get the live version with `get_artifact`, then call `publish_files` with that
  slug and `base_version`, listing only the files that changed (patch mode keeps the rest).
- Only the owner can share it (from the artifact page on claude.ai).

## 11. Known gaps and things to check

Research agents flagged these as thin or estimated. A Nepali cook or family member should review them.

- Quantities that are estimates rather than from one tested recipe: dhikri, ghonghi, bagiya
  fillings, sinki ko jhol, sukuti sadeko, tsampa / butter tea, juju dhau (home method is simplified),
  samay baji (composite), chatamari batter water, yomari dough water, kinema curry, tongba, wachipa.
- Culture facts with only one source: wachipa (one recipe source), sekuwa's link to Limbu/Rai in
  Dharan, khapse's Sherpa link, bagiya's Pous Sankranti link, dhikri's dhiki (foot-mill) detail.
- Not specific to Nepal: the malpua recipe is general North Indian; tilkut's link to Maghe
  Sankranti in Nepal is inferred; panipuri is not a Kathmandu-specific recipe.
- The lakhamari detail page uses a maida (white flour) home version; traditional batter is
  rice, black lentil and wheat. The Tihar link comes from the card text, not from a source.
- Kheer's recipe is large (4 L milk, serves 8-10); halve it for a family.
- Tilkut's photo is small (250px), because it is the only one on Commons.
- Bara vs woh naming is disputed across sources.

## 12. Ideas not built yet

- A "community map" of Nepal showing where each kitchen is.
- A festival calendar (which dish on which day, in Bikram Sambat and Gregorian dates).
- Nepali-language version of the pages.
- More communities: Magar, Gurung, Tamang, Dolpo, Muslim and Marwari kitchens of Nepal.
