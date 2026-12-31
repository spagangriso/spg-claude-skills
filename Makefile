SKILLS_HOME := $(HOME)/.claude/skills
REPO_DIR    := $(shell pwd)

# Directories at repo root that contain a SKILL.md and don't start with _ or .
SKILLS := $(sort $(patsubst ./%/SKILL.md,%,$(shell find . -mindepth 2 -maxdepth 2 -name SKILL.md ! -path './_*' ! -path './.*' ! -path '* *')))

.PHONY: install uninstall list help

help:
	@echo "Targets:"
	@echo "  install    Symlink each skill into $(SKILLS_HOME)"
	@echo "  uninstall  Remove symlinks managed by this repo"
	@echo "  list       Show skills in this repo and their install status"

install:
	@mkdir -p $(SKILLS_HOME)
	@if [ -z "$(SKILLS)" ]; then \
		echo "No skills found (add a directory at the repo root)."; \
		exit 0; \
	fi
	@for skill in $(SKILLS); do \
		src="$(REPO_DIR)/$$skill"; \
		dst="$(SKILLS_HOME)/$$skill"; \
		if [ -L "$$dst" ] && [ "$$(readlink "$$dst")" = "$$src" ]; then \
			printf "  already linked : %s\n" "$$skill"; \
		elif [ -e "$$dst" ] || [ -L "$$dst" ]; then \
			printf "  skip (exists)  : %s\n" "$$skill"; \
		else \
			ln -s "$$src" "$$dst" && printf "  installed      : %s\n" "$$skill"; \
		fi; \
	done

uninstall:
	@for skill in $(SKILLS); do \
		dst="$(SKILLS_HOME)/$$skill"; \
		src="$(REPO_DIR)/$$skill"; \
		if [ -L "$$dst" ] && [ "$$(readlink "$$dst")" = "$$src" ]; then \
			rm "$$dst" && printf "  removed : %s\n" "$$skill"; \
		else \
			printf "  skip    : %s (not managed by this repo)\n" "$$skill"; \
		fi; \
	done

list:
	@if [ -z "$(SKILLS)" ]; then \
		echo "No skills found."; \
	else \
		printf "%-30s %s\n" "SKILL" "STATUS"; \
		printf "%-30s %s\n" "-----" "------"; \
		for skill in $(SKILLS); do \
			dst="$(SKILLS_HOME)/$$skill"; \
			src="$(REPO_DIR)/$$skill"; \
			if [ -L "$$dst" ] && [ "$$(readlink "$$dst")" = "$$src" ]; then \
				status="installed (linked)"; \
			elif [ -e "$$dst" ]; then \
				status="exists (not managed)"; \
			else \
				status="not installed"; \
			fi; \
			printf "%-30s %s\n" "$$skill" "$$status"; \
		done; \
	fi
