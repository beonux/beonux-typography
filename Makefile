.PHONY: build check preview

build:
	@python3 tools/build_content.py
	@python3 tools/build_search.py
	@rm -rf public
	@ssg build -f ssg.toml
	@mkdir -p public/assets
	@cp -a assets/docs-search.js assets/type-try.js assets/search-en.json assets/search-fr.json assets/marks public/assets/
	@cp -a assets/_root/. public/

# Fails while a finished font is missing, so an unfinished page cannot go online.
check: build
	@python3 tools/check.py

preview: build
	@python3 -m http.server 8790 --directory public --bind 127.0.0.1
