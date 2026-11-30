import pytest
from src.main import calculate_severity_weight, calculate_ddr_weight, calculate_automation_pass_rate_weight, demo

def test_calculate_severity_weight():
    assert calculate_severity_weight('Critical') == 5
    assert calculate_severity_weight('High') == 3
    assert calculate_severity_weight('Medium') == 1
    assert calculate_severity_weight('Low') == 0.5
    assert calculate_severity_weight('Unknown') == 0

def test_calculate_ddr_weight():
    assert calculate_ddr_weight(100) == 0
    assert calculate_ddr_weight(50) == 0.5
    assert calculate_ddr_weight(0) == 1

def test_calculate_automation_pass_rate_weight():
    assert calculate_automation_pass_rate_weight(1.0) == 1
    assert calculate_automation_pass_rate_weight(0.5) == 0.5
    assert calculate_automation_pass_rate_weight(0) == 0

def test_demo():
    result = demo()
    # Calculation:
    # Severity: (2*5) + (3*3) + (5*1) + (10*0.5) = 10 + 9 + 5 + 5 = 29
    # DDR: 1 - (80/100) = 0.2
    # Automation: 0.95
    # Total: 29 * 0.2 * 0.95 = 5.8 * 0.95 = 5.51
    assert result['total_weight'] == pytest.approx(5.51)
