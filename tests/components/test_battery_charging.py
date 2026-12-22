"""Tests for the battery_charging binary sensor's generated code."""

from pathlib import Path

from .conftest import HUB_YAML, defines, generate_cpp

BATTERY = """
binary_sensor:
  - platform: ratgdo
    type: battery_charging
    id: battery
    name: Battery charging
"""


def test_battery_charging_is_on_while_charging(tmp_path: Path) -> None:
    main = generate_cpp(tmp_path, HUB_YAML + BATTERY)
    observed = {k for k, v in defines().items() if k.endswith("_OBSERVED") and v == "1"}
    assert observed == {"RATGDO_BATTERY_STATE_OBSERVED"}
    assert "hub->set_battery_charging_publisher(" in main
    assert "BatteryState::CHARGING" in main


def test_battery_charging_stays_unknown_until_reported(tmp_path: Path) -> None:
    assert "publish_initial_state" not in generate_cpp(tmp_path, HUB_YAML + BATTERY)
