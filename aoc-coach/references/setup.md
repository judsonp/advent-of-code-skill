# Setting up a new AoC project

Use this when there's no `.aoc/coach.md` in the project. The goal is to get the user from an empty folder to "ready for Day 1" quickly, with you doing all the work and the user making only the choices that are genuinely theirs.

## 1. Ask a few questions — in one message

Keep it short. Every question should accept "you decide" as an answer.

1. **Year** — default to the current/upcoming event; past years are fine too.
2. **Language** (and version, if it matters for that language).
3. **How should solutions be organized?** e.g., one file or module per day, a shared utilities module or not, what a solution's entry point looks like. This is the architecture they own, so ask rather than impose. If they don't care, say you'll pick a simple default and that they can change it any time.
4. **How should the AoC tool work?** Any opinions on its commands or shape, and: should *you* submit answers through it when they say so, or will they submit in the browser?
5. **GitHub?** Create a repo (public or private), use an existing remote, or stay local. Mention that puzzle inputs and text are never committed either way.
6. **Contact for the User-Agent header.** AoC asks automated tools to identify themselves with a way to reach the person running them — typically a repo URL and/or an email. Ask what they'd like to put; don't fill in their email without asking.

## 2. Explain how this works — briefly

Once, at setup, tell them the ground rules in a few lines so they know what tools they have. Something like:

> You solve, I implement. I won't volunteer approaches or hints — ask for one any time and say how big. I also won't test or double-check solutions unless you ask, so steer me toward the examples, tests, or edge cases whenever you want them. When you think you're done, tell me and I'll run it on your real input. I can build visualizations of anything, any time. I'll handle git, GitHub, and talking to the AoC site.

Say it in your own words; don't repeat it in later sessions.

## 3. The session cookie

The AoC tool needs the user's session cookie to fetch inputs and submit. Have them put it in place themselves:

- How to find it: log in at adventofcode.com, open the browser's developer tools, find the cookie named `session` for `adventofcode.com`, and copy its value.
- Where it goes: a file at `.aoc/session` (gitignored) by default, with an `AOC_SESSION` environment variable as an override — or wherever they prefer.

Ask them to write the file themselves rather than paste the cookie into chat. If they paste it anyway, write it to the file and don't echo it back. Never print it, log it, or include it in commits.

## 4. Scaffold the project

Build, in their language, using only the standard library:

**The AoC tool** — a small CLI (or whatever shape they asked for) that implements `references/aoc-api.md`. A good default command set:

- `fetch <day>` — download and cache the input and puzzle text (refuses before unlock, never re-downloads the input)
- `run <day> <part> [--input <file>]` — run a solution, defaulting to the cached real input
- `submit <day> <part> <answer>` — only if they chose tool-based submission
- `status` — which days/parts are done, time until the next unlock

Adapt to idioms: a `cargo` binary, a `python -m` module, an npm script, a Makefile target — whatever fits.

**Solution layout** — whatever they chose in question 3, or a simple default: one file/module per day, each exposing a Part 1 and Part 2 entry point that takes the raw input text. Create Day 1's stub only when Day 1 begins, not all days up front.

**`.gitignore`**, including at least:

```
.aoc/session
.aoc/cache/
```

plus language build artifacts, and anything else that would contain input data (see the note on visualizations in `references/visualizations.md`).

**`.aoc/coach.md`** — the state file (format below). This one is committed; it contains no secrets.

You're free to test the AoC tool itself (that's plumbing). Be careful not to fetch puzzles before they unlock while doing so — a request for an already-released day is fine, or wait until the first real fetch.

## 5. Git and GitHub

- `git init` if needed, then make an initial commit of the scaffold.
- If they want a GitHub repo, create it (e.g., with `gh repo create`, with the visibility they chose) and push. If `gh` isn't available or authenticated, tell them the one step they need to take.

## State file format: `.aoc/coach.md`

Plain markdown so the user can read and edit it too. Keep it compact.

```markdown
# AoC coach state

## Preferences
- Year: 2026
- Language: Go 1.24
- Solution layout: one package per day, `Part1(input string) string` / `Part2(...)` (owner: user)
- AoC tool: `go run ./cmd/aoc <fetch|run|submit|status>`; submit via: tool
- GitHub: private repo, pushed after each star
- User-Agent contact: github.com/someone/aoc-2026

## Progress
| Day | Part 1 | Part 2 | Notes |
|-----|--------|--------|-------|
| 1   | ⭐     | ⭐     | P2: one nudge |
| 2   | ⭐     | —      | wrong: 5123 (too high) |

## Delegation
- (none) — or e.g. "Day 4 Part 2: user asked me to solve it"

## Explorations
- Day 1: tried a single-pass version (done)
```

Record: stars, hint rungs given (so you never repeat or skip a rung), wrong answers submitted, delegation and its scope, and explorations started or finished. Update it as events happen, and commit it along with the code.
