
def analyze_impact(resource, severity):
    impacts = {
        "CPU": "Application slowdown and processing delays",
        "Memory": "Application instability and possible crashes",
        "Disk": "Storage exhaustion and write failures"
    }

    priorities = {
        "CRITICAL": ("P1", "Immediate investigation"),
        "WARNING": ("P2", "Investigate and monitor"),
        "NORMAL": ("P4", "Routine monitoring")
    }

    priority, action = priorities.get(
        severity.upper(),
        ("P3", "Manual review")
    )

    impact = (
        "No threshold violation detected"
        if severity.upper() == "NORMAL"
        else impacts.get(resource, "Potential service degradation")
    )

    return {
        "resource": resource,
        "severity": severity,
        "priority": priority,
        "potential_impact": impact,
        "recommended_action": action
    }


if __name__ == "__main__":
    print("=== INCIDENT IMPACT ANALYSIS ===")

    scenarios = [
        ("CPU", "CRITICAL"),
        ("Memory", "WARNING"),
        ("Disk", "CRITICAL"),
        ("CPU", "NORMAL")
    ]

    for resource, severity in scenarios:
        result = analyze_impact(resource, severity)

        print("\n-----------------------------")
        for key, value in result.items():
            print(f"{key}: {value}")
