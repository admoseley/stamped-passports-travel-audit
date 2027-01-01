<!-- Maintainer: keep this resource aligned with SKILL.md and the two output templates. Bracketed template fields are intentionally filled per trip. -->

# Optional mechanical validator

Python 3 standard library only:

```sh
python3 scripts/validate-itinerary.py examples/valid-itinerary.json
```

Run from the skill folder. Exit 0 means no supported mechanical issues; 1 means findings; 2 means malformed input. Input is JSON: `days` array with `date` (YYYY-MM-DD), `meals` object containing nonempty breakfast/lunch/dinner descriptions, and `events` array. Events need title, start and end ISO-8601 offset-bearing timestamps. Events represent mandatory occupied blocks including separately entered transport/buffers. Optional alternatives should not be placed in this timeline.

Optional `costs` array: id, amount (number or null), currency (three-letter code), mandatory (boolean), included_in (parent ID or null). Amount is already the extended party total. Package components use their parent's ID and are excluded from summation. Unknown mandatory amounts are flagged. Output subtotals remain separated by currency; they exclude optional lines. Currency on an unknown amount must still be stated.

This compact interchange format does not replace the richer handoff schema. The helper checks required meals, timestamp validity/order, overlaps across all days, duplicate IDs, package parent references, and mandatory unknown prices. It cannot check routing realism, minimum transfer buffers, actual meal benefits, source truth, or whether data omitted from the JSON exists in reality.
