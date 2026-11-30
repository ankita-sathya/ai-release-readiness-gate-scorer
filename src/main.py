import json

def calculate_severity_weight(severity: str) -> float:
    """Calculate weight based on severity."""
    return {'Critical': 5, 'High': 3, 'Medium': 1, 'Low': 0.5}.get(severity, 0)

def calculate_ddr_weight(monthly_ddr: int) -> float:
    """Calculate weight based on monthly DDR."""
    return max(0, 1 - (monthly_ddr / 100))

def calculate_automation_pass_rate_weight(pass_rate: float) -> float:
    """Calculate weight based on automation pass rate."""
    return max(0, pass_rate)

def demo() -> dict:
    """Run the release-gate calculator on sample data."""
    data = {
        'open_severities': {'Critical': 2, 'High': 3, 'Medium': 5, 'Low': 10},
        'monthly_ddr': 80,
        'automation_pass_rate': 0.95
    }
    severity_weight = sum(calculate_severity_weight(sev) * count for sev, count in data['open_severities'].items())
    ddr_weight = calculate_ddr_weight(data['monthly_ddr'])
    automation_weight = calculate_automation_pass_rate_weight(data['automation_pass_rate'])
    total_weight = severity_weight * ddr_weight * automation_weight
    return {'total_weight': total_weight}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
