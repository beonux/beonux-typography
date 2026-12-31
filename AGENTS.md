# Working in beonux-typography

- Write in `pages/en` and `pages/fr`. Both languages have the same headings.
- `content/`, `public/` and the search files are generated. Do not edit or commit them.
- Copy fonts only from a commit of beonux-fonts whose Lean check is green.
- Write a decision that somebody will question into `docs/adr/`, and a new package with its reason into `docs/DEPENDENCIES.md`.
- `make check`, `make scripts` and `make coverage` must pass before every commit.
- After a change to a size, a space or a colour, run `python3 tools/facts.py` and `make prove`. Commit the facts.
- Going online is the owner's decision. `pages.yml` publishes main only, and only after the owner has put the Cloudflare token into the environment `production`.
- A release is called `beonux-typography 0.0.1 (Prodigy)`. The name of the series is the one in the `AGENTS.md` of beonux-core. Tags and branches have the number only.
