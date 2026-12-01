# Smart Traffic Signal Simulator — Testing Guide

## Run the prototype
From the repository root:
```bash
python src/smart_traffic_controller.py
```

## Run unit tests
From the repository root:
```bash
python -m unittest discover -s tests -v
```

## Test coverage
| Test case | Expected result |
|---|---|
| One approach has largest queue | That approach is selected |
| All queues equal | North selected by fixed tie order |
| All queues zero | North selected, 10 seconds |
| Queue count 100 | Green time capped at 50 seconds |
| Negative count | ValueError |
| Count greater than 100 | ValueError |
| Decimal count | TypeError |
| Missing approach | ValueError |
| Unexpected approach | ValueError |
| Text count | TypeError |

The test cases are included in the repository. Report them as passed only after running the command and checking the test output.
