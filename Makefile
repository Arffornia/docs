# Arffornia docs — `make check` is what CI runs.
SYSTEM  := architecture/arffornia
VIEWS   := $(basename $(notdir $(wildcard $(SYSTEM)/views/*.yaml)))
OUT     := docs/assets/diagrams
INFRA   ?= ../infra
# draw.io desktop CLI: `drawio` on Linux; the Homebrew cask (macOS) installs only the app bundle.
DRAWIO  ?= $(shell command -v drawio 2>/dev/null || echo /Applications/draw.io.app/Contents/MacOS/draw.io)
ICONS   := -icons .noodle/icons

.PHONY: check build serve lint-diagrams diagrams discover test-scripts stack clean progression-lint progression-check progression-generate progression-alt-check progression-proof slice-proof

check: test-scripts progression-alt-check progression-proof slice-proof lint-diagrams build

test-scripts:     ## offline tests of the board, chantier and progression scripts (Python 3.9+; schema tests need jsonschema, balance tests scipy)
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_*.py'

stack:            ## print Brian's stack of chantiers (REST; GH_TOKEN or the gh CLI)
	python3 -B scripts/chantiers.py

build:            ## build the site, failing on broken links or warnings
	mkdocs build --strict

serve:            ## live preview on http://127.0.0.1:8000
	mkdocs serve

lint-diagrams:    ## Noodle check + lint of every view
	@for v in $(VIEWS); do echo "noodle: $$v"; noodle render $(SYSTEM) -view $$v $(ICONS) || exit 1; done

diagrams:         ## render every view, both themes, PNG + editable SVG (needs draw.io; PNG scale capped at ~3900 px, wider exports get cropped headless)
	@mkdir -p $(OUT)
	@for v in $(VIEWS); do for t in dark light; do \
	  noodle render $(SYSTEM) -view $$v $(ICONS) -theme $$t -o $(OUT)/$$v.$$t.drawio && \
	  W=$$(grep -o 'pageWidth="[0-9]*"' $(OUT)/$$v.$$t.drawio | head -1 | tr -dc 0-9) && \
	  S=$$(awk -v w=$$W 'BEGIN{s=3900/(w+40); if(s>2)s=2; printf "%.2f", s}') && \
	  $(DRAWIO) -x -f png -s $$S --border 20 -o $(OUT)/$$v.$$t.png $(OUT)/$$v.$$t.drawio && \
	  $(DRAWIO) -x -f svg --embed-diagram -o $(OUT)/$$v.$$t.drawio.svg $(OUT)/$$v.$$t.drawio || exit 1; \
	done; done

discover:         ## refresh Kubernetes facts from the infra repo (INFRA=path)
	./scripts/discover.sh $(INFRA) $(SYSTEM)/discovered

clean:
	rm -rf site

progression-lint: ## convert the current tree (spec 017) and lint it
	python3 -B scripts/progression.py convert docs/specs/017-progression-model/current-tree-2026-07-31.json -o /tmp/arffornia-model-v1.json
	python3 -B scripts/progression.py lint /tmp/arffornia-model-v1.json

MODEL ?= /tmp/arffornia-model-v1.json
PROGRESSION := docs/specs/017-progression-model
# Off by default so a run shows the shipped mod. RECIPES=<recipes.jsonl> tries recipes over the dump before
# the mod ships them (recipe_graph.py compact --recipes).
RECIPES ?=
progression-check: ## completability against a recipe dump (DUMP=dir of /arffornia dump recipes; MODEL=snapshot JSON, default the 31 Jul tree); editor checks in /tmp/arffornia-checks.json
	@test -n "$(DUMP)" || { echo "usage: make progression-check DUMP=<dump dir> [MODEL=<snapshot.json>]"; exit 2; }
	python3 -B scripts/progression.py convert docs/specs/017-progression-model/current-tree-2026-07-31.json -o /tmp/arffornia-model-v1.json
	python3 -B scripts/recipe_graph.py compact $(DUMP) -o /tmp/arffornia-recipe-graph.json --equivalents $(PROGRESSION)/staged-equivalents.json $(if $(RECIPES),--recipes $(RECIPES))
	python3 -B scripts/recipe_graph.py check /tmp/arffornia-recipe-graph.json $(MODEL) --json /tmp/arffornia-completability.json --markdown /tmp/arffornia-completability.md || true
	python3 -B scripts/progression_check.py $(MODEL) --graph /tmp/arffornia-recipe-graph.json -o /tmp/arffornia-checks.json --markdown /tmp/arffornia-checks.md

progression-generate: ## propose milestones for every mod from a recipe dump (DUMP=dir); draft snapshot in /tmp/arffornia-proposal.json, checked, hand graphs compared in /tmp/arffornia-checklist.md; GEN_ARGS=extra flags
	@test -n "$(DUMP)" || { echo "usage: make progression-generate DUMP=<dump dir>"; exit 2; }
	python3 -B scripts/progression.py convert docs/specs/017-progression-model/current-tree-2026-07-31.json -o /tmp/arffornia-model-v1.json
	python3 -B scripts/recipe_graph.py compact $(DUMP) -o /tmp/arffornia-recipe-graph.json --equivalents $(PROGRESSION)/staged-equivalents.json $(if $(RECIPES),--recipes $(RECIPES))
	python3 -B scripts/progression_gen.py /tmp/arffornia-recipe-graph.json -o /tmp/arffornia-proposal.json --checks /tmp/arffornia-proposal-checks.json --report /tmp/arffornia-proposal.md --register /tmp/arffornia-excluded-mods.md --design /tmp/arffornia-proposal-design.json --throughput /tmp/progression-throughput.json --compare /tmp/arffornia-model-v1.json --checklist /tmp/arffornia-checklist.json --tags $(PROGRESSION)/mod-tags.json --tutorial $(PROGRESSION)/stage1-tutorial.json --names $(PROGRESSION)/milestone-names.json --basics $(PROGRESSION)/basics.json $(GEN_ARGS)

progression-alt-check: ## spec 029 gains and lints on the 028 recipes and the 029 examples (no dump needed; CI)
	@set -e; D=$$(mktemp -d "$${TMPDIR:-/tmp}/arffornia-alt.XXXXXX"); trap 'rm -rf "$$D"' EXIT; \
	python3 -B scripts/recipe_graph.py compact scripts/fixtures/029-alternatives -o "$$D/graph.json"; \
	python3 -B scripts/alternatives.py "$$D/graph.json" --tags $(PROGRESSION)/mod-tags.json -o "$$D/alternatives.json"

PROOF_DUMP ?= scripts/fixtures/pack-2026-12-22/nopack.tar.xz
PROOF_ALTS ?= scripts/fixtures/029-alternatives/pack-overlay.jsonl
# One directory per run, so two worktrees running make check at once do not share files. A failing step prints its
# own report.
progression-proof: ## generate the tree from the committed full-pack dump and fail on any completability, milestone or machine error; then the same pack with the spec 029 examples, so the base-only pass runs (CI)
	@set -e; D=$$(mktemp -d "$${TMPDIR:-/tmp}/arffornia-proof.XXXXXX"); trap 'rm -rf "$$D"' EXIT; \
	run() { log="$$D/step.log"; "$$@" > "$$log" 2>&1 || { cat "$$log"; echo "progression-proof failed: $$*"; exit 1; }; }; \
	mkdir "$$D/dump"; tar -xJf $(PROOF_DUMP) -C "$$D/dump"; \
	(cd "$$D/dump" && shasum -a 256 -c "$(CURDIR)/$(dir $(PROOF_DUMP))SHA256SUMS" > /dev/null) || { echo "progression-proof: dump checksum mismatch"; exit 1; }; \
	run python3 -B scripts/recipe_graph.py compact "$$D/dump" -o "$$D/graph.json" --equivalents $(PROGRESSION)/staged-equivalents.json; \
	run python3 -B scripts/progression_gen.py "$$D/graph.json" -o "$$D/proposal.json" --report "$$D/proposal.md" --tags $(PROGRESSION)/mod-tags.json --tutorial $(PROGRESSION)/stage1-tutorial.json --names $(PROGRESSION)/milestone-names.json --basics $(PROGRESSION)/basics.json; \
	run python3 -B scripts/recipe_graph.py check "$$D/graph.json" "$$D/proposal.json" --json "$$D/completability.json"; \
	run python3 -B scripts/progression_check.py "$$D/proposal.json" --graph "$$D/graph.json" -o "$$D/checks.json"; \
	run python3 -B scripts/alternatives.py "$$D/graph.json" --tags $(PROGRESSION)/mod-tags.json --model "$$D/proposal.json" -o "$$D/alternatives.json"; \
	run python3 -B scripts/recipe_graph.py compact "$$D/dump" -o "$$D/graph-alts.json" --equivalents $(PROGRESSION)/staged-equivalents.json --recipes $(PROOF_ALTS); \
	run python3 -B scripts/progression_gen.py "$$D/graph-alts.json" -o "$$D/proposal-alts.json" --report "$$D/proposal-alts.md" --tags $(PROGRESSION)/mod-tags.json --tutorial $(PROGRESSION)/stage1-tutorial.json --names $(PROGRESSION)/milestone-names.json --basics $(PROGRESSION)/basics.json; \
	run python3 -B scripts/progression_check.py "$$D/proposal-alts.json" --graph "$$D/graph-alts.json" -o "$$D/checks-alts.json"; \
	run python3 -B scripts/alternatives.py "$$D/graph-alts.json" --tags $(PROGRESSION)/mod-tags.json --model "$$D/proposal-alts.json" -o "$$D/alternatives-alts.json"; \
	python3 -c "import json,sys; L=lambda p: json.load(open(p))['summary']; c,a,b=L(sys.argv[1]),L(sys.argv[2]),L(sys.argv[3]); print(f\"proof: {c['milestones']} milestones, {c['ok']} ok, {c['error']} error; machine routes {a['routes']}, {a['error']} error, {a['warning']} warning; with the 029 examples {b['alternatives']} alternatives, {b['error']} error\"); sys.exit('progression-proof: the shipped alternatives or the examples read as base recipes' if not a['alternatives'] or b['alternatives'] <= a['alternatives'] else 0)" "$$D/checks.json" "$$D/alternatives.json" "$$D/alternatives-alts.json"

SLICE         ?= $(PROGRESSION)/slice-2026-12.json
SLICE_DUMP    ?= scripts/fixtures/demo-2026-12-22/demo.tar.xz
slice-proof: ## playable slice (docs#183): the tree of the full pack passes with and without alternatives, and so does the pinned order of the demo on a dump of the demo pack, whose mods are then compared with each other (balance.py; CI). BALANCE_ARGS=--update-baseline drops what a change fixed, --markdown <file> writes the report
	@set -e; D=$$(mktemp -d "$${TMPDIR:-/tmp}/arffornia-slice.XXXXXX"); trap 'rm -rf "$$D"' EXIT; \
	run() { log="$$D/step.log"; "$$@" > "$$log" 2>&1 || { cat "$$log"; echo "slice-proof failed: $$*"; exit 1; }; }; \
	unpack() { mkdir "$$2"; tar -xJf "$$1" -C "$$2"; (cd "$$2" && shasum -a 256 -c "$(CURDIR)/$$(dirname "$$1")/SHA256SUMS" > /dev/null) || { echo "slice-proof: checksum mismatch in $$1"; exit 1; }; }; \
	report() { python3 -B scripts/recipe_graph.py check $$1 "$$2" "$$3" --json "$$4.json" --markdown "$$4.md" > /dev/null || test -s "$$4.json"; }; \
	unpack $(PROOF_DUMP) "$$D/pack"; unpack $(SLICE_DUMP) "$$D/demo"; \
	run python3 -B scripts/recipe_graph.py compact "$$D/pack" -o "$$D/graph.json" --equivalents $(PROGRESSION)/staged-equivalents.json; \
	run python3 -B scripts/recipe_graph.py compact "$$D/demo" -o "$$D/demo.json" --equivalents $(PROGRESSION)/staged-equivalents.json; \
	run python3 -B scripts/progression_gen.py "$$D/graph.json" -o "$$D/proposal.json" --report "$$D/proposal.md" --tags $(PROGRESSION)/mod-tags.json --tutorial $(PROGRESSION)/stage1-tutorial.json --names $(PROGRESSION)/milestone-names.json --basics $(PROGRESSION)/basics.json; \
	run python3 -B scripts/progression_gen.py "$$D/demo.json" -o "$$D/slice-model.json" --pin $(SLICE) --tags $(PROGRESSION)/mod-tags.json --tutorial $(PROGRESSION)/stage1-tutorial.json; \
	report "" "$$D/graph.json" "$$D/proposal.json" "$$D/full"; report --base-only "$$D/graph.json" "$$D/proposal.json" "$$D/full-base"; \
	report "" "$$D/demo.json" "$$D/slice-model.json" "$$D/slice"; report --base-only "$$D/demo.json" "$$D/slice-model.json" "$$D/slice-base"; \
	failed=0; for t in full slice; do echo "$$t:"; python3 -B scripts/slice.py "$$D/$$t.json" "$$D/$$t-base.json" || { cat "$$D/$$t.md" "$$D/$$t-base.md"; failed=1; }; done; \
	python3 -B scripts/balance.py "$$D/demo.json" "$$D/slice-model.json" $(BALANCE_ARGS) || failed=1; \
	test $$failed = 0
