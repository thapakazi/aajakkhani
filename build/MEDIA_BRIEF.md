# Brief: find one article and one video per dish

We run a static site of Nepali home dishes (see SPEC.md in this folder's parent). Each dish has a
detail page. For each dish assigned to you, find:

1. **One article** worth reading: a good recipe or feature about the dish, ideally by a Nepali
   writer or a Nepali publication (Kathmandu Post, Onlinekhabar English, Nepali Times, Himalayan
   Times, ECS Nepal, Republica, a Nepali food blog), or a respected food site. English. Must load.
   Not Wikipedia (we already cite it). Prefer pages that explain the dish AND show how it is made.
2. **One YouTube video** that shows the dish being made (preferred) or explains it well. Prefer:
   home cooks or Nepali channels, clear steps, decent quality, ideally English or with English
   subtitles (Nepali-language is fine if it is clearly the best visual guide; say so).
   Avoid: shorts under 1 minute, reaction/vlog videos where the dish is a passing moment,
   videos about a different dish with the same name, compilations.

How to search: use WebSearch (e.g. `yomari recipe youtube`, `site:youtube.com yomari`) and WebFetch.

**Verify every video** with YouTube oEmbed, which also confirms it can be embedded:

```bash
curl -s "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=VIDEO_ID&format=json"
```

A JSON reply with "title" and "author_name" means it exists and is embeddable. "Unauthorized",
"Not Found" or an HTML page means reject it and find another. Use the title and author from oEmbed,
not from search snippets. Never invent or guess a video ID.

**Verify every article** loads (WebFetch or `curl -s -o /dev/null -w "%{http_code}" -L -A "Mozilla/5.0" URL`
gives 200) and is actually about this dish.

Output: write a JSON file (path given in your task) holding ONE array, one object per dish, in the
order given:

```json
{
  "slug": "<given slug, unchanged>",
  "article": {"title": "page title", "site": "publication or blog name", "url": "https://...", "why": "one short line: what the reader gets from it"},
  "video": {"id": "11-char YouTube id", "title": "oEmbed title", "channel": "oEmbed author_name", "lang": "English | Nepali | Hindi | no speech", "why": "one short line: what the viewer gets from it"}
}
```

If you truly cannot find a good one, set "article" or "video" to null rather than using a weak match.
Check the file parses: `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" FILE`.

Final reply: the file path, how many dishes got a video and an article, and any dish where you
were unsure or found nothing (one line each). Nothing else.
