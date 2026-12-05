# Brief: research Nepali dishes for detail pages

We are building a static site listing dishes cooked in Nepali homes, grouped by community.
Each dish gets its own detail page, modelled on a "first-time cook's guide": what it is,
where it comes from, what to buy, each step, and what "right" looks like.

For EACH dish assigned to you, research on the web (WebSearch / WebFetch: Wikipedia, Nepali
food blogs, recipe sites, news features, academic papers on fermented foods etc.). Use at least
2 sources per dish and cross-check. Write everything IN YOUR OWN WORDS: do not copy recipe text
or paragraphs from any source. Quantities and steps are facts you can restate; prose is not.

If a dish is not usually cooked at home (e.g. tongba is brewed, chhurpi is made by herders,
juju dhau by specialist potters/dairy families), still give a home-friendly method if one exists,
and say plainly in "notes" how it is usually made or bought.

Output: write a JSON file (path given in your task) holding ONE array, one object per dish, in
the order given, with exactly these keys:

{
  "slug": "<given slug, unchanged>",
  "name": "<given name>",
  "also_called": ["other spellings / names, incl. Nepal Bhasa, Limbu, Maithili names if known"],
  "summary": "1 sentence, under 30 words",
  "about": ["2-3 short paragraphs: what it is, taste and texture, how it is eaten and with what"],
  "culture": ["1-2 short paragraphs: community, region, festival or ritual role, history, any story"],
  "serves": "e.g. 4",
  "hands_on": "e.g. 30 min",
  "total": "e.g. 1 hr 30 min (note any fermenting/soaking/drying days)",
  "difficulty": "Easy | Medium | Hard",
  "ingredients": [{"group": "optional sub-heading or empty string", "items": ["quantity + item, US-friendly with metric, e.g. '1 cup (200 g) black lentils (maas), soaked overnight'"]}],
  "steps": ["one clear step per string, imperative, for a first-time cook; 6-14 steps"],
  "looks_right": ["2-4 bullets: what done/right looks, smells, feels like"],
  "tips": ["2-4 bullets: common mistakes, substitutions available outside Nepal (US grocery / Indian store)"],
  "variations": ["1-4 bullets: regional or community variations"],
  "serve_with": ["2-5 items"],
  "notes": "optional string: e.g. 'Usually bought, not made at home' or empty string",
  "sources": [{"title": "page title", "url": "https://..."}]
}

Rules:
- Valid JSON only (double quotes, no comments, no trailing commas). Check it parses with
  `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>` before finishing.
- Only real URLs you actually opened. No invented facts; if unsure, leave it out.
- Keep it tight: this is a page, not an essay.
- Final reply to me: just the file path, the number of dishes written, and any dish where you
  were unsure of a fact (one line each). Nothing else.
