---
name: skill-name
description: One-line description shown in the skill list — be specific about what triggers this skill.
triggers:
  - natural language phrase that invokes this skill
  - another trigger phrase
  - TRIGGER ALWAYS AND ONLY when the user's message starts with the exact prefix '/skill-name'. Do not trigger for general code questions, explanations, or chat.
# dependencies:      # optional: list CLI tools or packages this skill needs
#   - some-tool
---

If to be triggered by specific "commands". add e.g. "You have been activated via the `/skill-name` command. Follow the following instructions." here.

# Skill Title

Brief paragraph on what this skill does and when to use it.

## Step 1: First Action

What to do first. Be concrete — name files, commands, or APIs.

## Step 2: Second Action

Continue the workflow. Use numbered sub-steps when order matters:

1. Do this first.
2. Then this.
3. Finally this.

## Step 3: Deliver Output

Describe the expected output format or what the user should see when done.

## Notes

- Any caveats, edge cases, or constraints.
- Keep this section short — one bullet per point.
