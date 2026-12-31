# spg-skills

Personal [Claude Code](https://claude.ai/code) skills. Skills are symlinked into `~/.claude/skills/` on install, so edits here take effect immediately.

## Install

```bash
make install
```

Run again at any time — already-installed skills are skipped, and skills installed outside this repo are left untouched.

## Add a skill

```bash
cp -r _template my-skill-name
# edit my-skill-name/SKILL.md
make install
```

Any directory at the repo root that contains a `SKILL.md` and doesn't start with `_` or `.` is treated as a skill (no spaces in the name).
If additional helper code is needed, place it inside a `scripts` folder inside the new skill folder.
If additional deeper / longer documentation is needed, place it inside `references` inside the new skill folder.

To ensure a skill is triggered for specific workflows, add in the `triggers` an appropriate instruction as in the template.

## Remove a skill

```bash
make uninstall   # removes symlinks for all skills in this repo
```

Only symlinks pointing back to this repo are removed. To remove a single skill, delete its symlink from `~/.claude/skills/` directly.

## Commands

| Command          | Description                                      |
|------------------|--------------------------------------------------|
| `make install`   | Symlink new skills into `~/.claude/skills/`      |
| `make uninstall` | Remove this repo's symlinks from `~/.claude/skills/` |
| `make list`      | Show each skill and its install status           |
| `make help`      | Print available targets                          |
