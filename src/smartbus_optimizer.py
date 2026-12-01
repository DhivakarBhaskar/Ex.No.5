"""Transparent SmartBus route-demand scoring prototype.

Uses manually supplied or synthetic data only. It does not connect to
live transport systems or dispatch vehicles.
"""

def analyse_route(route_id, waiting_passengers, current_occupancy, bus_capacity):
    """Analyse one route and return a transparent officer-review suggestion.

    Counts must be integers (booleans and decimal values are rejected).
    """
    if not isinstance(route_id, str) or not route_id.strip():
        raise ValueError("route_id must be a non-empty string")

    values = {
        "waiting_passengers": waiting_passengers,
        "current_occupancy": current_occupancy,
        "bus_capacity": bus_capacity,
    }
    for name, value in values.items():
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")

    if waiting_passengers < 0:
        raise ValueError("waiting_passengers cannot be negative")
    if bus_capacity <= 0:
        raise ValueError("bus_capacity must be greater than zero")
    if current_occupancy < 0:
        raise ValueError("current_occupancy cannot be negative")
    if current_occupancy > bus_capacity:
        raise ValueError("current_occupancy cannot exceed bus_capacity")

    occupancy_percent = current_occupancy / bus_capacity * 100
    waiting_pressure = min(waiting_passengers / 40, 1) * 100
    priority_score = 0.6 * occupancy_percent + 0.4 * waiting_pressure

    if priority_score >= 70:
        recommendation = "OFFICER_REVIEW"
        reason = (
            "The calculated priority score is at least 70; "
            "a transport officer should review the route."
        )
    else:
        recommendation = "NORMAL_MONITORING"
        reason = (
            "The calculated priority score is below 70; "
            "continue normal monitoring."
        )

    return {
        "route_id": route_id.strip(),
        "occupancy_percent": round(occupancy_percent, 2),
        "waiting_pressure": round(waiting_pressure, 2),
        "priority_score": round(priority_score, 2),
        "recommendation": recommendation,
        "reason": reason,
    }


if __name__ == "__main__":
    sample = analyse_route(
        route_id="R12",
        waiting_passengers=35,
        current_occupancy=42,
        bus_capacity=50,
    )
    print("SmartBus prototype result")
    for key, value in sample.items():
        print(f"{key}: {value}")
