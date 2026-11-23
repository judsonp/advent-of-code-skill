# Talking to adventofcode.com

The AoC tool you build at setup must follow these rules. AoC is run by one person on a budget, and its author has asked automated tools to be polite; getting this right is non-negotiable no matter how the user wants the tool shaped.

## Etiquette (always)

- **Cache everything; never re-download an input.** A user's input never changes. Fetch it once, store it, and read from disk from then on.
- **Don't request anything before it unlocks.** Puzzles unlock at midnight US Eastern (UTC−5, `America/New_York` in December) on their day. If a requested day isn't out yet, compute the time remaining and tell the user instead of making the request. Don't poll waiting for unlock.
- **Identify the tool.** Send a `User-Agent` that names the tool and gives the contact the user chose at setup, e.g. `aoc-tool (github.com/someone/aoc-2026; someone@example.com)`.
- **Throttle.** Space requests out (a few seconds minimum) and never retry in a loop. Leaderboard JSON, if the user ever wants it, no more than once every 15 minutes.
- **Don't redistribute.** Inputs and puzzle text live only in the gitignored cache. They never get committed, pasted into public places, or embedded into committed files.
- **Don't assume 25 days.** 2025 had 12 puzzles. Determine the number of days for a year from the event's calendar page (`/{year}`) once and cache it, rather than hardcoding.

## Authentication

Every request that's specific to the user sends the cookie `session=<value>`, read from `.aoc/session` or the `AOC_SESSION` environment variable (or wherever setup put it). If the cookie is missing or rejected (responses that redirect to login, or say to log in), tell the user plainly how to refresh it — cookies last about a month.

## Endpoints

### Input — `GET /{year}/day/{day}/input`

Returns the raw input as plain text. Store it byte-for-byte in the cache (e.g. `.aoc/cache/{year}/{day:02}/input.txt`). Inputs end with a trailing newline; leave it in the file and let solution parsing handle it.

A 400/404 or a body like "Please don't repeatedly request this endpoint before it unlocks!" means it's not available (not unlocked, or bad cookie). Don't retry automatically.

### Puzzle text — `GET /{year}/day/{day}`

The HTML page. The puzzle description is in one `<article class="day-desc">` per unlocked part. Extract those and convert to readable markdown/text (keep `<code>`, `<pre>`, and `<em>` emphasis — AoC uses `<em>` for important details), and cache as e.g. `.aoc/cache/{year}/{day:02}/puzzle.md`.

Re-fetch this page only when there's new content: once after Part 1 is accepted (Part 2 appears then), and optionally once after Part 2 is accepted. The page also shows "Your puzzle answer was …" for solved parts, which the `status` command can use if needed.

### Submit — `POST /{year}/day/{day}/answer`

Form-encoded body: `level=<1|2>&answer=<answer>`, with `Content-Type: application/x-www-form-urlencoded`.

The response is HTML; the message is inside `<article>`. Strip the tags and relay the text to the user **as written**. Common outcomes:

| Message contains | Meaning | Tool should |
|---|---|---|
| "That's the right answer" | Star earned | Record it; trigger the after-star steps in SKILL.md |
| "That's not the right answer" | Wrong; may add "your answer is too high/low" | Record the answer and any high/low; relay as written |
| "You gave an answer too recently" | Cooldown; includes wait time ("You have 1m 23s left to wait") | Relay the wait time; don't auto-retry |
| "You don't seem to be solving the right level" | Already solved, or Part 1 not done | Relay; refresh status |

Wrong answers trigger growing cooldowns, so the tool should keep a record of answers already submitted for each part (in the cache or state file). Before submitting, if the same answer was already rejected — or the record shows it's on the wrong side of a known "too high"/"too low" — tell the user that fact and let them decide. That's reporting their own history back to them, not judging the answer.

Never submit without the user's explicit instruction.

## Parsing answers from solutions

Solutions may return numbers or strings (some puzzles have text answers). Submit exactly what the solution produced, trimmed of surrounding whitespace.
