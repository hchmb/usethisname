# usethisname.com

3 new names with an available .com, every day.

- `names.json`: the names, newest first. `seen` is the first day a name was on the site
- `private.json`: how many private names wait in each category. The names are not in this project
- `src.html`: the page
- `wall.html`, `wall.json`: The Wall, names for sale by their owners, and its list of spots
- `build.py`: checks every name at the .com registry, writes the date when one is registered, builds the site

The site rebuilds after each change and every 6 hours. The history of this project shows when each name was first added.
