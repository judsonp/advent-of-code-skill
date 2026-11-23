## --- Day 3: Lamp Inspection ---

The workshop's main hall is lit by one very long row of lamps, numbered `0`, `1`, `2`, and so on. Before the big night, a team of inspectors walked the row. Each inspector wrote down the *inclusive* range of lamp numbers they checked, one range per line.

For example:

```
3-7
5-11
14-16
10-12
```

The first inspector checked lamps `3`, `4`, `5`, `6`, and `7`. The second checked lamps `5` through `11`, and so on.

The head elf wants to know how much of the row has been covered. In the example above, *13* distinct lamps were checked by at least one inspector.

Analyze the inspection reports. *How many distinct lamps were checked by at least one inspector?*

## --- Part Two ---

It turns out the inspection process itself nudges each lamp's calibration a little. A lamp that was checked an *odd* number of times ends up out of calibration and needs to be reset.

In the example above, lamps `3`, `4`, `8`, `9`, `12`, `14`, `15`, and `16` were each checked an odd number of times, so *8* lamps need to be reset.

*How many lamps need to be reset?*
