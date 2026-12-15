.DEFAULT_GOAL := help
.PHONY: help check check-grc render generate build serve links dashboard

help: ## Show available commands
	@printf "Available targets:\n"
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

check: ## Validate metadata, links/assets, generated blocks, and GRC smoke
	python3 tools/lesson_metadata.py check

check-grc: ## Run static GRC smoke validation only
	python3 tools/lesson_metadata.py check-grc

render: ## Regenerate lesson meta/nav/flowgraph blocks and derived docs
	python3 tools/lesson_metadata.py render
	python3 tools/lesson_metadata.py generate

generate: ## Generate index, SUMMARY, and dashboard from metadata
	python3 tools/lesson_metadata.py generate

dashboard: ## Generate docs/dashboard.md only
	python3 tools/lesson_metadata.py generate-dashboard

build: check ## Build mdBook site (runs check first)
	mdbook build

serve: ## Serve mdBook site locally
	mdbook serve

links: ## Check local/offline links with lychee
	lychee --config .lychee.toml --offline 'docs/**/*.md' 'README.md' 'CONTRIBUTING.md'
