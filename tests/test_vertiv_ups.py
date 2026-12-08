"""Unit tests for the Vertiv/Liebert UPS section, checks and graphing."""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "local/lib/python3"))

from cmk.agent_based.v2 import Metric, Result, State
from cmk.graphing.v1.graphs import Graph
from cmk.graphing.v1.metrics import Metric as MetricDef
from cmk.graphing.v1.perfometers import Perfometer
from cmk.graphing.v1.translations import Translation
from cmk_addons.plugins.oposs_vertiv_ups.agent_based import (
    vertiv_ups,
    vertiv_ups_battery,
    vertiv_ups_environment,
    vertiv_ups_power,
)
from cmk_addons.plugins.oposs_vertiv_ups.graphing import (
    translations as graphing_translations,
)
from cmk_addons.plugins.oposs_vertiv_ups.graphing import (
    vertiv_ups as graphing,
)

PREFIX = "oposs_vertiv_ups_"
INDEX = {d.key: i for i, d in enumerate(vertiv_ups.OID_DEFINITIONS)}


def parse(**values: str) -> dict:
    """Parse one SNMP row where only the given OID keys carry a value."""
    row = [""] * len(vertiv_ups.OID_DEFINITIONS)
    for key, value in values.items():
        row[INDEX[key]] = value
    return vertiv_ups.parse_vertiv_ups([row])


# ============================================================================
# Parser
# ============================================================================


@pytest.mark.parametrize(
    "fallback_key, raw, output_key, expected",
    [
        ("battery_voltage_std", "545", "battery_voltage", 54.5),
        ("input_frequency_std", "500", "input_frequency", 50.0),
        ("output_frequency_std", "500", "output_frequency", 50.0),
        ("output_current_std", "52", "output_current", 5.2),
        ("battery_charge_std", "97", "battery_charge", 97.0),
        ("battery_runtime_std", "12", "battery_runtime_seconds", 720.0),
    ],
)
def test_fallback_uses_its_own_converter(fallback_key, raw, output_key, expected):
    assert parse(**{fallback_key: raw})[output_key] == pytest.approx(expected)


def test_primary_wins_over_fallback():
    section = parse(battery_voltage="54.1", battery_voltage_std="999")
    assert section["battery_voltage"] == pytest.approx(54.1)


def test_zero_is_a_value_and_does_not_fall_back():
    section = parse(output_load="0", output_load_std="55")
    assert section["output_load"] == 0.0


def test_unconvertible_primary_falls_back():
    section = parse(battery_voltage="n/a", battery_voltage_std="545")
    assert section["battery_voltage"] == pytest.approx(54.5)


def test_unconvertible_value_is_left_out_not_zero():
    section = parse(output_load="garbage", battery_charge="95")
    assert "output_load" not in section
    assert section["battery_charge"] == 95.0


def test_output_source_falls_back_to_rfc1628_mapping():
    # RFC1628 upsOutputSource: 4 = bypass (in the Liebert map 4 means booster)
    assert parse(output_source_std="4")["output_source"] == "bypass"
    assert parse(output_source_std="3")["output_source"] == "normal"


def test_liebert_output_source_keeps_its_own_mapping():
    assert parse(output_source="2", output_source_std="3")["output_source"] == "bypass"


def test_string_system_status_is_mapped():
    assert parse(system_status="Normal Operation")["system_status"] == "normal"


def test_empty_table_gives_empty_section():
    assert vertiv_ups.parse_vertiv_ups([]) == {}


# ============================================================================
# Checks
# ============================================================================

FULL_SECTION = parse(
    system_status="Normal Operation",
    output_source="1",
    battery_charge="100",
    battery_voltage="54.4",
    battery_current="1.2",
    battery_temperature="24.0",
    battery_runtime="45",
    input_voltage="231.3",
    input_frequency="50.0",
    input_current="1.1",
    input_power_factor="0.98",
    input_voltage_max="235.0",
    input_voltage_min="228.0",
    input_blackout_count="2",
    output_voltage="230",
    output_current="1.5",
    output_power="300",
    output_load="22",
    output_frequency="50.0",
    output_apparent_power="330",
    output_power_factor="0.91",
    output_apparent_power_rating="1500",
    ambient_temperature="23.5",
)


def run_checks(section: dict) -> list:
    results = []
    for module, name in (
        (vertiv_ups_battery, "vertiv_ups_battery"),
        (vertiv_ups_power, "vertiv_ups_power"),
        (vertiv_ups_environment, "vertiv_ups_environment"),
    ):
        plugin = getattr(module, f"check_plugin_{name}")
        results += list(plugin.check_function(plugin.check_default_parameters, section))
    return results


def test_checks_yield_only_prefixed_and_defined_metrics():
    defined = {
        v.name for v in vars(graphing).values() if isinstance(v, MetricDef)
    }
    yielded = [r.name for r in run_checks(FULL_SECTION) if isinstance(r, Metric)]
    assert yielded
    assert all(name.startswith(PREFIX) for name in yielded), yielded
    assert set(yielded) <= defined, set(yielded) - defined


def test_full_section_is_ok():
    states = {r.state for r in run_checks(FULL_SECTION) if isinstance(r, Result)}
    assert states == {State.OK}


@pytest.mark.parametrize("module, name, key", [
    (vertiv_ups_battery, "vertiv_ups_battery", "battery_temperature"),
    (vertiv_ups_environment, "vertiv_ups_environment", "ambient_temperature"),
])
def test_zero_degrees_is_a_reading(module, name, key):
    plugin = getattr(module, f"check_plugin_{name}")
    section = dict(FULL_SECTION, **{key: 0.0})
    metrics = {
        r.name: r.value
        for r in plugin.check_function(plugin.check_default_parameters, section)
        if isinstance(r, Metric)
    }
    assert metrics[PREFIX + key] == 0.0


def test_missing_ambient_temperature_is_unknown():
    plugin = vertiv_ups_environment.check_plugin_vertiv_ups_environment
    section = {k: v for k, v in FULL_SECTION.items() if k != "ambient_temperature"}
    results = list(plugin.check_function(plugin.check_default_parameters, section))
    assert [r.state for r in results if isinstance(r, Result)] == [State.UNKNOWN]


def test_rfc1628_frequency_does_not_trip_levels():
    plugin = vertiv_ups_power.check_plugin_vertiv_ups_power
    section = parse(system_status="2", output_load="20", output_frequency_std="500")
    results = list(plugin.check_function(plugin.check_default_parameters, section))
    assert all(r.state == State.OK for r in results if isinstance(r, Result))


# ============================================================================
# Graphing
# ============================================================================


def test_graphing_names_are_prefixed():
    for obj in vars(graphing).values():
        if isinstance(obj, MetricDef | Graph | Perfometer):
            assert obj.name.startswith(PREFIX), obj.name


def test_translations_cover_the_old_names():
    defined = {
        v.name for v in vars(graphing).values() if isinstance(v, MetricDef)
    }
    translation = graphing_translations.translation_oposs_vertiv_ups
    assert isinstance(translation, Translation)
    for old, rename in translation.translations.items():
        assert rename.metric_name == PREFIX + old
        assert rename.metric_name in defined
    assert {PREFIX + old for old in translation.translations} == defined
