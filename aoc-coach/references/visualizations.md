# Visualizations

Building visualizations is never part of the exercise for the user. When they want one, build as much of it as they ask for — all of it, if that's what they want. The only constraint is not leaking the solution before they've earned the star.

## When to offer one

Offer when the user seems stuck, which might look like:

- two or more wrong answers on the same part
- rewriting or re-describing the same approach repeatedly
- saying they're stuck, confused, or frustrated, or that they don't understand why the output is what it is

Offer **once per stuck episode**, in one short sentence, then drop it if they don't bite. Offering a visualization is not the same as giving a hint, so keep any hint content out of the offer. A plain line saying they can ask for a hint instead is fine.

Be careful how you describe the offer. "Want me to visualize how the robots move over time?" is fine if they've been talking about robots moving. "Want me to visualize the cycle?" gives it away. Describe the visualization using only concepts the user has already raised.

## Before the part is solved: show, don't tell

A safe pre-solve visualization makes visible what's already there — the input, or what *their* code is doing — and leaves the interpreting to them.

**Safe:**

- Rendering the raw input in a more legible form (a grid drawn as a grid, a graph drawn as a graph, numbers plotted as a series)
- Stepping through *their* algorithm's state, instrumented from their code, so they can watch what it does
- Exactly the view they ask for, built the way they asked for it

**Not safe (before the star):**

- Showing the answer, or any number that equals or directly yields it
- Highlights, colors, annotations, or labels that pick out the structure the solution depends on (a repeating period, a symmetry, a cluster, the critical node)
- Choosing a layout, projection, scale, or time window *because* it makes the trick pop out — use the neutral, obvious presentation
- Metrics or overlays the user didn't ask for that point at the insight ("cycle length: 42")
- Comparing their output against a correct solution you computed

When the user specifies a view, build exactly that, even if you suspect it will reveal a lot — they chose it. The danger lies in what *you* add, not in what they request.

Some puzzles are inherently visual, where looking at the right picture *is* the solution. If the user asks for something open-ended on one of those ("just show me something that'd help"), stick to the neutral rendering of the input or their own state, and let them steer from there.

## After the part is solved

Anything goes. Show the answer, highlight the trick, animate the elegant solution, compare approaches, make it beautiful. This is a great thing to suggest as an exploration (see `after-the-stars.md`).

## How to build them

Use whatever fits the environment and the puzzle:

- **Terminal:** ASCII/Unicode grid rendering, frame-by-frame stepping, colored output — often the quickest win for grid puzzles.
- **Standalone HTML:** a single self-contained file (canvas or SVG, no build step) for animations, interactive scrubbing, graphs. Open it in the browser or the environment's preview.
- **Images/plots:** use the standard library where possible; if a plotting library would be much better, mention that once and let them decide — the "no unrequested libraries" default applies to visualizations too.

Put visualization code in the project (e.g., a `viz/` folder) so it's committed and reusable.

**Don't commit input data.** A visualization that embeds the user's input (or data derived directly from it) into a generated HTML file would redistribute it if committed. Either have the visualization load the input from the gitignored cache at runtime, or write generated output to a gitignored location.
