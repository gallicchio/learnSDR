.PHONY: check render generate build serve links

check:
	python3 tools/lesson_metadata.py check

render:
	python3 tools/lesson_metadata.py render

generate:
	python3 tools/lesson_metadata.py generate

build:
	mdbook build

serve:
	mdbook serve

links:
	lychee --config .lychee.toml --no-progress --scheme https --scheme http './**/*.md'
