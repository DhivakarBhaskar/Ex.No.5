"""Educational four-way smart traffic signal timing simulator.

Uses manually supplied/synthetic queue counts. It does not connect to
sensors or control real traffic lights.
"""

APPROACH_ORDER = ("North", "South", "East", "West")
MAX_GREEN_SECONDS = 50


def recommend_signal(vehicle_counts):
    """Return a deterministic signal recommendation for one intersection."""
    if not isinstance(vehicle_counts, dict):
        raise TypeError("vehicle_counts must be a dictionary")
    if set(vehicle_counts.keys()) != set(APPROACH_ORDER):
        raise ValueError(
            "vehicle_counts must contain exactly North, South, East and West"
        )

    for approach in APPROACH_ORDER:
        count = vehicle_counts[approach]
        if type(count) is not int:
            raise TypeError(f"{approach} vehicle count must be an integer")
        if not 0 <= count <= 100:
            raise ValueError(f"{approach} vehicle count must be between 0 and 100")

    highest_queue = max(vehicle_counts.values())
    selected = next(
        approach for approach in APPROACH_ORDER
        if vehicle_counts[approach] == highest_queue
    )
    green_seconds = min(10 + 2 * highest_queue, MAX_GREEN_SECONDS)

    return {
        "selected_approach": selected,
        "vehicle_count": highest_queue,
        "green_seconds": green_seconds,
        "reason": f"{selected} has the largest waiting queue.",
    }


if __name__ == "__main__":
    sample_counts = {"North": 12, "South": 25, "East": 8, "West": 16}
    result = recommend_signal(sample_counts)
    print("Smart Traffic Signal Simulation")
    print(f"Selected approach : {result['selected_approach']}")
    print(f"Waiting vehicles  : {result['vehicle_count']}")
    print(f"Suggested green   : {result['green_seconds']} seconds")
    print(f"Reason            : {result['reason']}")
