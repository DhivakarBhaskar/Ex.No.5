# SmartBus Prototype — Testing Notes

## Run
From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Test coverage
| Test | Input / condition | Expected behaviour |
|---|---|---|
| Low demand | 2 waiting, 5 occupied, capacity 50 | NORMAL_MONITORING |
| High occupancy | 45 occupied, capacity 50 | OFFICER_REVIEW |
| High waiting count | 80 waiting | Waiting pressure capped at 100 |
| Threshold boundary | 10 waiting, 50 occupied, capacity 50 | Score exactly 70; OFFICER_REVIEW |
| Blank route | Whitespace route ID | ValueError |
| Negative waiting | -1 waiting | ValueError |
| Occupancy over capacity | 51 occupied, capacity 50 | ValueError |
| Zero capacity | Capacity 0 | ValueError |
| Decimal/text count | 2.5 or "two" | TypeError |
| Negative occupancy | -1 occupied | ValueError |

The tests are included in the repository. Only report them as passed after executing the command in your own environment.
