# vauxyy

A source repository for the Paperly reader. It lists comic websites and says which built-in Paperly
engine reads each one. It contains **no code**: Paperly never downloads or runs anything from here,
it only reads this list.

## Use it in Paperly

Sources → **Repositories**. `vauxyy` is already there. To add it by hand, choose *Add repository* and
paste `https://github.com/vaujx/vauxyy`. Then search, pick a site, tap **Add**, and open it from the Library.

## Engines

| engine     | for sites built on                        |
|------------|-------------------------------------------|
| `madara`   | the Madara / WP Manga WordPress theme     |
| `themesia` | the MangaThemesia (MangaReader) theme     |
| `generic`  | any other site, configured from `options` (see CONTRIBUTING.md) |
| `nhentai`  | nhentai.net's JSON API (18+; must set `"nsfw": true`) |

## Cloudflare and JavaScript

Paperly reads pages with plain requests first. If a site blocks that, a hidden browser loads the page
(this passes automatic checks). If a site wants a person to tick a box, Paperly asks you to open its
built-in browser once; pass the check, tap **Done**, and reading works because the browser's cookies are
shared. Sources that only show chapters after JavaScript runs can set `"render": "browser"`.

## Adding a site

See [CONTRIBUTING.md](CONTRIBUTING.md). Run `python3 scripts/validate.py` before you push.

## 18+ sources

Entries with `"nsfw": true` are hidden unless the person turns on *Show 18+ sources*. Adding one, and
opening it the first time, shows an age and legality confirmation.

## Content and responsibility

The sites listed are third-party websites. This repository does not host or copy any comics. Only list
sites you are allowed to link to and that you have rights or permission to use; a catalog that points at
unauthorised copies can draw takedown notices. Remove any site on request from its owner.
