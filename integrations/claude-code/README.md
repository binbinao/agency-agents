# Claude Code Integration

The Agency was built for Claude Code. No conversion needed — agents work
natively with the existing `.md` + YAML frontmatter format.

## Install

```bash
# Copy all agents to your Claude Code agents directory
./scripts/install.sh --tool claude-code

# Or manually copy a category
cp engineering/*.md ~/.claude/agents/
```

## Activate an Agent

In any Claude Code session, reference an agent by name:

```
Activate Frontend Developer and help me build a React component.
```

```
Use the Reality Checker agent to verify this feature is production-ready.
```

## Slash Command: `/using-agency-agents`

This repository includes a project-scoped command at
`.claude/commands/using-agency-agents.md`. Start Claude Code from the repository root
and pass a task:

```
/using-agency-agents Build an accessible React onboarding flow
```

The command inspects the agent catalog, ranks 3–5 matches with S/A/B recommendation
levels, and waits for you to choose one or more agents before continuing the task in
the selected role. To use it in another project, copy the command to that project's
`.claude/commands/` directory or to `~/.claude/commands/`.

## Agent Directory

Agents are organized into divisions. See the [main README](../../README.md) for
the full Agency roster.
