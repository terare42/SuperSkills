# Writing a SuperSkill

`python tools/check.py` enforces the rules marked with a check.

## Description

It is the only part Claude sees before choosing, and it shares a small budget with every other installed skill.

- ✓ Starts with "Use", and says when to load the skill, not what the skill contains
- ✓ Has a "Not for" boundary that names the nearest lookalike
- ✓ At most 320 characters, on one line, without `: `, ` #` or `<`, which break YAML or the listing
- Trigger words first, in the words people type, with a few Turkish ones in parentheses

## Body

- ✓ Frontmatter holds exactly `name` and `description`; the name equals the folder
- ✓ At most 170 lines. After compaction only the start of a skill is restored, so the essentials come first
- ✓ Sections: Core model, Build order, Traps, Invariants, Prove it, Beyond (Router and Craft are exempt)
- Leave out what Claude already knows. Keep what changes a decision
- Each build step ends with "Prove:" and an observation, not "it compiles"
- Traps are filed by symptom, because the symptom is what the reader has
- Give the reason for a rule instead of capital letters

## References

- ✓ Links exist and sit one level deep, in `references/`
- `references/tutorials.md` is generated: change `tools/data/`, not the file

## Adding a skill

1. Collect real failures in the domain first. Without them, there is nothing to write.
2. Write the skill, then add its row to step 3 of the Router: when it opens, what to take instead, and which skill opens with it under which condition. The checker fails without all four columns.
3. Test routing with a fresh agent: prompts that should load it, and near misses that should not.
4. Compare one task with and without the skill. If the results match, cut or drop it.
5. Raise `version` in `plugins/SuperSkill/.claude-plugin/plugin.json`.

## Sources

- https://code.claude.com/docs/en/skills
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://agentskills.io/specification
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
