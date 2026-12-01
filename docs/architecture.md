# SmartBus Prototype — Architecture Notes

## Purpose
This document describes the small, deterministic prototype used in Experiment 05. It analyses manually supplied or synthetic route demand and returns a recommendation for a human officer to review.

## Data flow
1. A caller supplies route ID, waiting passenger count, current occupancy and bus capacity.
2. Input validation checks required types and allowed ranges.
3. The analysis calculates occupancy percentage and waiting pressure.
4. A weighted priority score is calculated.
5. The recommendation module returns OFFICER_REVIEW or NORMAL_MONITORING with an explanation.

## Components
| Component | Responsibility |
|---|---|
| Input | Receive route-level values |
| Validation | Reject blank IDs, non-integer counts, negative counts, zero capacity and occupancy above capacity |
| Analysis | Calculate occupancy percentage and waiting pressure |
| Scoring | Apply the documented weighted formula |
| Recommendation | Compare score with the demonstration threshold |
| Human review | Officer makes any operational decision |

## Formula
- occupancy_percent = current_occupancy / bus_capacity × 100
- waiting_pressure = min(waiting_passengers / 40, 1) × 100
- priority_score = 0.6 × occupancy_percent + 0.4 × waiting_pressure

The weights and threshold are teaching/demo assumptions. They are not validated transport-planning standards and must not be used for live dispatch without calibration, operational review and safety assessment.

## Scope boundaries
The prototype has no live GPS, ticketing, passenger-counter, MTC database, mobile app or dispatch integration. It is not a demand forecast or timetable optimiser.
