# aoc-coach

An agent skill for doing [Advent of Code](https://adventofcode.com) with an AI pair programmer — without letting the AI take away the fun part.

**You solve. The agent implements.** It turns your ideas into code, runs it, talks to the AoC site, manages git and GitHub, and builds any visualization you want. It won't volunteer approaches, slip you hints, or quietly fix your logic. And it won't auto-test or self-verify your solutions: you decide when and how to check your work.

## What it does

| Zone | Owner |
|---|---|
| Puzzle insight: the algorithm, the trick, why an answer is wrong | **You, always** |
| Solution code | **Agent writes it, you direct it.** Architecture is yours unless you hand it over. |
| Plumbing: fetching and caching inputs, submitting, scaffolding, git/GitHub | **Agent, entirely** |
| Visualizations | **Agent, entirely.** Offered when you're stuck, and they never leak the answer before you've solved it. |

- **Hints only when you ask,** in graduated steps: nudge → concept → approach → walkthrough.
- **Faithful implementation.** If the code doesn't do what you said, the agent fixes it. If what you said doesn't solve the puzzle, that's yours to discover.
- **No automatic validation.** No auto-generated tests, example checks, or self-review of solution code. Ask for any of these and you'll get them, done thoroughly.
- **You decide when you're done.** That's when it runs your solution on the real input. It submits only when you say so, or you submit in the browser.
- **Polite to AoC.** Inputs are cached and never re-fetched, nothing is requested before it unlocks, requests carry a proper User-Agent and are throttled, and inputs and puzzle text are never committed.
- **After both stars,** it suggests things to explore: a faster algorithm it knows exists, lower memory use, generality, visualizations. Taking one up makes it a fresh puzzle under the same rules.

## Install

The skill is the [`aoc-coach/`](aoc-coach/) folder. It uses the standard `SKILL.md` format, so any agent that supports Agent Skills can load it.

### Claude Code

Personal, available in every project:

```bash
mkdir -p ~/.claude/skills && cp -r aoc-coach ~/.claude/skills/
```

Or per project: copy `aoc-coach/` into `<your-aoc-repo>/.claude/skills/`.

### Antigravity

Per workspace: copy `aoc-coach/` into `<your-aoc-repo>/.agents/skills/` (older versions use `.agent/skills/`).

Global: the path has varied across Antigravity versions (`~/.gemini/config/skills/` in current docs, `~/.gemini/antigravity/skills/` in earlier ones). Check the [Antigravity skills docs](https://antigravity.google/docs/skills) for your version.

### Other agents

Copy `aoc-coach/` wherever your agent loads skills from.

## Use

Open your agent in an empty folder and say something like:

> Let's set up Advent of Code 2026 in Python.

It will ask a few questions:

- language
- how you want solutions organized
- how you want the AoC tool to work
- GitHub preferences
- what contact info to put in the User-Agent

Then it scaffolds the project. You'll paste your AoC session cookie into a gitignored file yourself.

After that, just work: "Day 3. I think we parse each line into ranges and…", "I think that's it, run it", "submit", "can I get a small hint?", "can you show me what the grid looks like after each step?"

Progress and preferences are kept in `.aoc/coach.md` in your repo, so you can switch sessions or agents and pick up where you left off.

## Layout

```
aoc-coach/
├── SKILL.md                     # core rules: what the agent may and may not do
└── references/
    ├── setup.md                 # first-run interview, scaffolding, state file format
    ├── aoc-api.md               # how the AoC tool talks to adventofcode.com
    ├── visualizations.md        # when to offer, and how not to leak the answer
    └── after-the-stars.md       # post-solve exploration suggestions
```
