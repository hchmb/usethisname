# usethisname.com

I find names with an available .com for creators, companies and AI businesses.

- `names.json`: the names that were shown on the site, newest first. `seen` is the first day
- `private.json`: how many private names wait in each category. The names are not in this project
- `src.html`: the page
- `wall.html`, `wall.json`: The Wall, names for sale by their owners, and its list of spots
- `legal.md`, `legal.py`: the Terms and Privacy pages
- `worker.js`: X gets the pages without the share tags, so a link in a post has no picture. Everyone else gets the normal page
- `pages.py`: the Names, Prices, Newsletter and Questions pages, prices and answers read from `src.html`
- `count.html`, `not-me.html`: the visit count, and the page that takes a browser out of it
- `build.py`: checks every name at the .com registry, writes the date when one is registered, builds the site

Cloudflare builds the site after each change (`wrangler.jsonc`). The history of this project shows when each name was first added.
