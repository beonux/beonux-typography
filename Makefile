.PHONY: build check names test coverage scripts bench live-pictures prove preview

build:
	@python3 tools/build_content.py
	@python3 tools/build_search.py
	@rm -rf public
	@ssg build -f ssg.toml
	@mkdir -p public/assets
	@cp -a assets/docs-search.js assets/type-try.js assets/search-en.json assets/search-fr.json assets/marks public/assets/
	@cp -a assets/_root/. public/
	@python3 tools/finish.py
	@python3 tools/pack.py
	@python3 tools/prepare_publishing.py public

# Fails while a finished font is missing, so an unfinished page cannot go online.
check: names build
	@python3 tools/check.py
	@python3 tools/facts.py --check

# Every function and every test has a name after the rule of the standards.
names:
	@python3 -I scripts/check_names.py

test:
	@python3 -m unittest discover -s tests

# Fails if a line of a program in tools/ never runs in a test.
coverage:
	@python3 tools/coverage.py

# Uses the built site in Chrome. Fails if a part of a script never runs in a test.
scripts:
	@python3 tests/scripts.py

# How long the scripts and the programs take. Wants a quiet computer.
bench:
	@python3 tests/bench.py

# Asks cloudcdn.pro for every picture of the built site. Not part of check: the pictures go online with the release.
live-pictures: build
	@python3 tools/live_pictures.py public

prove:
	@python3 tools/facts.py --check
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

preview: build
	@python3 -m http.server 8790 --directory public --bind 127.0.0.1
