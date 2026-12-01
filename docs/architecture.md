# Smart Traffic Signal Simulator — Architecture

## Purpose
An educational Python simulator that recommends which of four intersection approaches should receive the next green signal based on manually supplied vehicle queue counts.

## Data flow
1. Input receives counts for North, South, East and West.
2. Validation checks exact keys, integer types and the 0–100 range.
3. Queue analysis identifies the largest count.
4. Tie handling uses the fixed order North, South, East, West.
5. Timing calculation applies the documented green-time formula.
6. Output returns the selected approach, count, duration and reason.

## Modules
| Module | Responsibility |
|---|---|
| Input | Accept four approach queue counts |
| Validation | Reject missing/extra keys and invalid values |
| Queue analysis | Find the maximum count |
| Tie handling | Select first matching approach in fixed order |
| Timing | Calculate suggested green duration |
| Output | Display a readable recommendation |

## Decision formula
`green_seconds = min(10 + 2 * highest_queue, 50)`

The minimum duration is 10 seconds because a zero queue produces 10 seconds. The maximum is capped at 50 seconds.

## Safety and scope
This project uses synthetic or manually entered values. It does not connect to cameras, road sensors, live traffic systems or physical signal controllers. It does not model pedestrian phases, emergency vehicles, turning movements or traffic safety constraints. The formula is an educational demonstration, not a validated signal-timing standard.
