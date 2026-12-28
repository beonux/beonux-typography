.PHONY: build check test coverage prove preview

build:
	@python3 tools/build_content.py
	@python3 tools/build_search.py
	@rm -rf public
	@ssg build -f ssg.toml
	@mkdir -p public/assets
	@cp -a assets/docs-search.js assets/type-try.js assets/search-en.json assets/search-fr.json assets/marks public/assets/
	@cp -a assets/_root/. public/
	@python3 tools/finish.py

# Fails while a finished font is missing, so an unfinished page cannot go online.
check: build
	@python3 tools/check.py
	@python3 tools/facts.py --check

test:
	@python3 -m unittest discover -s tests

# Fails if a line of a program in tools/ never runs in a test.
coverage:
	@python3 tools/coverage.py

prove:
	@python3 tools/facts.py --check
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

preview: build
	@python3 -m http.server 8790 --directory public --bind 127.0.0.1
