# Adding a site

1. Find out which theme the site uses. Open a series page and view the page source.
   - Contains `wp-manga` or `madara` (for example `li.wp-manga-chapter`) → `"engine": "madara"`.
   - Contains `ts_reader` or `#chapterlist` / `.bsx` → `"engine": "themesia"`.
   - Anything else is not supported yet; it needs a new engine in the Paperly app.
2. Add an entry to `index.json`:

```json
{
  "id": "short-lowercase-id",
  "name": "Display Name",
  "lang": "en",
  "engine": "madara",
  "baseUrl": "https://example.com",
  "nsfw": false,
  "render": "http",
  "version": 1,
  "options": { "listPath": "manga" },
  "note": ""
}
```

- `baseUrl`: the site root, no trailing slash. Sites move domains; update it and raise `version`.
- `nsfw`: `true` hides it unless the person turns on "Show 18+ sources".
- `render`: `"browser"` only if chapters or pages need JavaScript.
- `options.listPath`: the path of the series list. Usually `manga`; some sites use `manhua`, `webtoon` or `series`.
- `version`: raise it whenever you change an entry so Paperly offers **Update**.

3. Test it in Paperly: Library → the source → open a series → open a chapter. Check list, search,
   chapter list and pages all load.
4. Run `python3 scripts/validate.py`, then push.
