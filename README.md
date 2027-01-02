<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Growth Product Manager Agent: Learn if you have enough sign-ups to A/B test, before you wait a year for nothing. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Growth Product Manager: see where new users give up and what to test

AI agent skill for any AI assistant or agent.

<h3>Learn if you have enough sign-ups to A/B test, before you wait a year for nothing.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/growth-product-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of sample_size.py: a small lift needs over 20 months of traffic, a larger one needs about two." width="100%"></picture></p>

</div>

**Growth Product Manager Agent** is a free, open-source AI agent skill. It walks the first hour, maps the activation funnel and its blind spots and runs experiments even at low traffic. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What a small test can see</h3>

<img align="right" src="assets/row-1.svg" alt="What a small test can see: a captured run" width="470">

Give it the accounts you have per arm and it names the smallest lift the test can tell from chance.

<br clear="all">

<h3>The biggest drop is the pick</h3>

<img align="right" src="assets/row-2.svg" alt="The biggest drop is the pick: quoted from the worked example" width="470">

It counts each funnel step and shows which one loses the most accounts.

<br clear="all">

<h3>A change you can read without a test</h3>

<img align="right" src="assets/row-3.svg" alt="A change you can read without a test: quoted from the worked example" width="470">

Each experiment names a read date and a keep or revert line, so a small product still learns.

<br clear="all">

**What it won't do:** event tracking or metric builds (use the [Product Analyst Agent](https://github.com/bhaweshtibrewal/product-analyst-agent)) or sending lifecycle email at scale (use the [Lifecycle Messaging Manager Agent](https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Growth Product Manager agent owns the first hour and the loops that bring new users, for self-serve and
invite-led products.

1. **First-hour walk-through.** Fresh account, two widths, every seat that matters, one row per step.
2. **Activation definition.** Candidate events, retention of doers against non-doers and a written pick.
3. **Funnel map.** Self-serve or invite-led shape, each step's event and its blind spots.
4. **Biggest drop.** One step to fix, with evidence.
5. **Experiment card.** Hypothesis, read date and keep or revert rule, written before shipping.
6. **Sample size script.** `sample_size.py` answers "can we A/B test this?" with a number.
7. **Small-traffic method and cohort table.** Counts first when numbers are small.
8. **Lifecycle email, invites and the free tier as felt.**

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/growth-product-manager-agent
cd growth-product-manager-agent/skills/growth-product-manager-agent
python3 scripts/sample_size.py n --base 0.59 --target 0.62 --monthly 400
python3 scripts/sample_size.py n --base 0.59 --target 0.68 --monthly 400
python3 scripts/sample_size.py mde --base 0.59 --per-arm 150
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/growth-product-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only growth-product-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/growth-product-manager-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It reads your sign-up flow, onboarding and analytics events, then asks which action means a new account is activated. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/growth-product-manager-agent/SKILL.md` plus 6 reference files and 1 standard-library script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes. A missing number is `[DATA_NEEDED]`. Test data is excluded, and you say so.
- Evidence order: what real users did, then a full walk-through on the live product, then an owner's walk-through, then opinion (labelled).
- No growth trick that tracks people beyond the product's privacy settings, sends mail nobody approved or promises what the product does not do.
- Email words sent under a person's name, public button words, prices and limits need the named owner's yes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Sign-up opens next week. Walk the first hour and list what breaks."
- "Activation is low. Where do people drop off and what do we change?"
- "Design an experiment for the new onboarding checklist."
- "We have too little traffic for an A/B test. How do we judge this change?"
- "Review our lifecycle emails and suggest changes."
- "How do we turn invited users into account owners?"
- "What should a free user see when they hit a limit?"
- "Which event should count as activation?"
- "We get 300 sign-ups a month. Can we A/B test this?"

## Example prompts

```text
Walk our first hour as a new owner and as an invited user. The flow starts at /signup. Report one row per step with severity.

Map our activation funnel from the events in src/analytics/ and list every blind spot before we trust the numbers.

We get about 300 sign-ups a month and 40% finish onboarding. Can we A/B test a change that aims for 48%? Give me the number and an experiment card.

Pick our activation event from the last two months of events. Compare week-4 retention of doers and non-doers.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Growth Product Manager Agent is one folder in the open Agent Skills format (`skills/growth-product-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/growth-product-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install growth-product-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/growth-product-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only growth-product-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/growth-product-manager-agent
mkdir -p ~/.agents/skills && cp -R growth-product-manager-agent/skills/growth-product-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Growth Product Manager Agent?

Growth Product Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It walks the first hour, maps the activation funnel and its blind spots and runs experiments even at low traffic.

### Does Growth Product Manager Agent work with my AI assistant?

Yes. Growth Product Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Growth Product Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Growth Product Manager Agent installed?

Run `npx skills add bhaweshtibrewal/growth-product-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Growth Product Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install growth-product-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/growth-product-manager-agent
/plugin install growth-product-manager-agent@growth-product-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/growth-product-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/growth-product-manager-agent
cp -R growth-product-manager-agent/skills/growth-product-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/growth-product-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/growth-product-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/growth-product-manager-agent/references/       playbooks, templates and checklists the workflow loads
skills/growth-product-manager-agent/scripts/          standard-library helper scripts
tests/                            tests for the scripts (python3 -I tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/growth-product-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the script does not see

`sample_size.py`: It does not see whether your traffic is steady, looking at the result before the end or more than two arms.
The formula is an estimate for large groups. Below about 30 per arm do not rely on it.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/growth-product-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Growth%20Product%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/growth-product-manager-agent/edit/main/skills/growth-product-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Growth Product Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
