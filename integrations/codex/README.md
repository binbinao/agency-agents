# Codex CLI Integration

The Agency ships two complementary Codex formats:

- **`using-agency-agents` skill** — a catalog-recommendation workflow (recommended)
- **Custom agent TOML files** — one standalone `.toml` per agent, via the convert pipeline

## Recommended: Install as a Skill

Current Codex versions load reusable workflows from `$CODEX_HOME/skills/`, or
`~/.codex/skills/` when `CODEX_HOME` is unset. Install the skill globally:

```bash
mkdir -p ~/.codex/skills/using-agency-agents
cp -R integrations/codex/skills/using-agency-agents/. ~/.codex/skills/using-agency-agents/
```

Start a new Codex session, then invoke it explicitly:

```text
$using-agency-agents Build an accessible React onboarding flow
```

Typing `/using-agency-agents Build an accessible React onboarding flow` is also
recognized: Codex sends it as literal input, and the skill description includes that
form. `$using-agency-agents` is the reliable native mention and appears in the `$`
menu.

The skill scans the Agency catalog, ranks 3–5 matching agents with S/A/B
recommendation levels, and waits for you to choose one or more agents before
continuing the task in the selected role.

## Custom Agent TOML Files

Converts all Agency agents into Codex custom agent TOML files. Each source
agent becomes one standalone `.toml` file containing the minimal Codex-required
fields: `name`, `description`, and `developer_instructions`.

### Prerequisites

- [Codex](https://developers.openai.com/codex/overview) installed

### Convert And Install

```bash
# Generate integration files (required on fresh clone)
./scripts/convert.sh --tool codex

# Install agents
./scripts/install.sh --tool codex
```

This copies generated agent files to `~/.codex/agents/`.

### Generated Format

Each generated file lives in:

```text
integrations/codex/agents/<slug>.toml
```

The mapping is intentionally minimal:

- `name` is copied from the source frontmatter unchanged
- `description` is copied from the source frontmatter unchanged
- `developer_instructions` contains the full Markdown body unchanged

Source-only metadata such as `color`, `emoji`, `vibe`, and other unsupported
frontmatter fields are omitted.

### Usage

After installation, reference the custom agent by name in Codex:

```text
Use the Frontend Developer agent to review this component.
```

Codex uses the `name` field inside the TOML file as the source of truth, so the
generated filename slug is only for filesystem safety.

## Legacy: Custom Prompt

Codex builds that still load custom prompts from `~/.codex/prompts/` can use the
provided prompt file:

```bash
mkdir -p ~/.codex/prompts
cp integrations/codex/using-agency-agents.md ~/.codex/prompts/
```

Depending on the Codex version, invoke it as `/using-agency-agents` or
`/prompts:using-agency-agents`.

Codex 0.172 does not expose files from `~/.codex/prompts/` as named slash entries; it
uses skills and presets. The skill installation above is the supported equivalent for
that version.

## Catalog Resolution

The workflow resolves the Agency checkout from the current project, then
`~/Documents/GitHub/agency-agents`, then another checkout under `$HOME`, and finally
individual agents in `~/.claude/agents/`.

## Regenerate

After modifying source agents:

```bash
./scripts/convert.sh --tool codex
./scripts/install.sh --tool codex
```

## Troubleshooting

### Codex integration not found

Generate the Codex artifacts before installing:

```bash
./scripts/convert.sh --tool codex
```

### Codex not detected

Make sure `codex` is in your PATH, or that `~/.codex/` already exists:

```bash
which codex
codex --help
```
