# Working in beonux-typography

- Write in `pages/en` and `pages/fr`. Both languages have the same headings.
- `content/`, `public/` and the search files are generated. Do not edit or commit them.
- Copy fonts only from a commit of beonux-fonts whose Lean check is green.
- `make check`, `make scripts` and `make coverage` must pass before every commit.
- After a change to a size, a space or a colour, run `python3 tools/facts.py` and `make prove`. Commit the facts.
- Going online is the owner's decision. No workflow here deploys the site.
