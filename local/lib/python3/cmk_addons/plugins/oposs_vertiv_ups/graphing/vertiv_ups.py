# Copyright (C) 2024 Manuel Oetiker <manuel@oetiker.ch>
# License: GNU General Public License v2

"""
Vertiv/Liebert UPS Graphing Definitions
Metrics, graphs, and perfometers for UPS monitoring
"""

from cmk.graphing.v1 import Title
from cmk.graphing.v1.graphs import Graph, MinimalRange
from cmk.graphing.v1.metrics import (
    Color,
    DecimalNotation,
    Metric,
    TimeNotation,
    Unit,
)
from cmk.graphing.v1.perfometers import Closed, FocusRange, Perfometer

# ============================================================================
# Unit Definitions
# ============================================================================

unit_percentage = Unit(DecimalNotation("%"))
unit_celsius = Unit(DecimalNotation("°C"))
unit_volts = Unit(DecimalNotation("V"))
unit_amperes = Unit(DecimalNotation("A"))
unit_watts = Unit(DecimalNotation("W"))
unit_hertz = Unit(DecimalNotation("Hz"))
unit_seconds = Unit(TimeNotation())


# ============================================================================
# Battery Metrics
# ============================================================================

metric_battery_charge = Metric(
    name="oposs_vertiv_ups_battery_charge",
    title=Title("Battery charge"),
    unit=unit_percentage,
    color=Color.GREEN,
)

metric_battery_temperature = Metric(
    name="oposs_vertiv_ups_battery_temperature",
    title=Title("Battery temperature"),
    unit=unit_celsius,
    color=Color.ORANGE,
)

metric_battery_runtime = Metric(
    name="oposs_vertiv_ups_battery_runtime",
    title=Title("Battery runtime"),
    unit=unit_seconds,
    color=Color.BLUE,
)

metric_battery_voltage = Metric(
    name="oposs_vertiv_ups_battery_voltage",
    title=Title("Battery voltage"),
    unit=unit_volts,
    color=Color.PURPLE,
)

metric_battery_current = Metric(
    name="oposs_vertiv_ups_battery_current",
    title=Title("Battery current"),
    unit=unit_amperes,
    color=Color.CYAN,
)


# ============================================================================
# Power Metrics
# ============================================================================

metric_output_load = Metric(
    name="oposs_vertiv_ups_output_load",
    title=Title("Output load"),
    unit=unit_percentage,
    color=Color.BLUE,
)

metric_output_power = Metric(
    name="oposs_vertiv_ups_output_power",
    title=Title("Output power"),
    unit=unit_watts,
    color=Color.PURPLE,
)

metric_output_voltage = Metric(
    name="oposs_vertiv_ups_output_voltage",
    title=Title("Output voltage"),
    unit=unit_volts,
    color=Color.GREEN,
)

metric_output_current = Metric(
    name="oposs_vertiv_ups_output_current",
    title=Title("Output current"),
    unit=unit_amperes,
    color=Color.CYAN,
)

metric_output_frequency = Metric(
    name="oposs_vertiv_ups_output_frequency",
    title=Title("Output frequency"),
    unit=unit_hertz,
    color=Color.ORANGE,
)

metric_output_apparent_power = Metric(
    name="oposs_vertiv_ups_output_apparent_power",
    title=Title("Output apparent power"),
    unit=Unit(DecimalNotation("VA")),
    color=Color.DARK_PURPLE,
)

metric_output_power_factor = Metric(
    name="oposs_vertiv_ups_output_power_factor",
    title=Title("Output power factor"),
    unit=Unit(DecimalNotation("")),
    color=Color.DARK_BLUE,
)

metric_output_apparent_power_rating = Metric(
    name="oposs_vertiv_ups_output_apparent_power_rating",
    title=Title("Output power rating"),
    unit=Unit(DecimalNotation("VA")),
    color=Color.DARK_GRAY,
)

metric_input_voltage = Metric(
    name="oposs_vertiv_ups_input_voltage",
    title=Title("Input voltage"),
    unit=unit_volts,
    color=Color.LIGHT_GREEN,
)

metric_input_voltage_max = Metric(
    name="oposs_vertiv_ups_input_voltage_max",
    title=Title("Input voltage max"),
    unit=unit_volts,
    color=Color.DARK_GREEN,
)

metric_input_voltage_min = Metric(
    name="oposs_vertiv_ups_input_voltage_min",
    title=Title("Input voltage min"),
    unit=unit_volts,
    color=Color.BROWN,
)

metric_input_current = Metric(
    name="oposs_vertiv_ups_input_current",
    title=Title("Input current"),
    unit=unit_amperes,
    color=Color.LIGHT_CYAN,
)

metric_input_frequency = Metric(
    name="oposs_vertiv_ups_input_frequency",
    title=Title("Input frequency"),
    unit=unit_hertz,
    color=Color.LIGHT_ORANGE,
)

metric_input_power_factor = Metric(
    name="oposs_vertiv_ups_input_power_factor",
    title=Title("Input power factor"),
    unit=Unit(DecimalNotation("")),
    color=Color.LIGHT_BLUE,
)

metric_input_blackout_count = Metric(
    name="oposs_vertiv_ups_input_blackout_count",
    title=Title("Input blackout count"),
    unit=Unit(DecimalNotation("")),
    color=Color.DARK_RED,
)


# ============================================================================
# Environmental Metrics
# ============================================================================

metric_ambient_temperature = Metric(
    name="oposs_vertiv_ups_ambient_temperature",
    title=Title("Ambient temperature"),
    unit=unit_celsius,
    color=Color.RED,
)


# ============================================================================
# Graphs
# ============================================================================

graph_battery_charge = Graph(
    name="oposs_vertiv_ups_battery_charge",
    title=Title("Battery Charge"),
    simple_lines=["oposs_vertiv_ups_battery_charge"],
    minimal_range=MinimalRange(
        lower=0,
        upper=100,
    ),
)

graph_battery_runtime = Graph(
    name="oposs_vertiv_ups_battery_runtime",
    title=Title("Battery Runtime"),
    simple_lines=["oposs_vertiv_ups_battery_runtime"],
)

graph_battery_temperature = Graph(
    name="oposs_vertiv_ups_battery_temperature",
    title=Title("Battery Temperature"),
    simple_lines=["oposs_vertiv_ups_battery_temperature"],
)

graph_battery_electrical = Graph(
    name="oposs_vertiv_ups_battery_electrical",
    title=Title("Battery Electrical"),
    simple_lines=["oposs_vertiv_ups_battery_voltage", "oposs_vertiv_ups_battery_current"],
    optional=["oposs_vertiv_ups_battery_current"],
)

graph_output_load = Graph(
    name="oposs_vertiv_ups_output_load",
    title=Title("UPS Output Load"),
    simple_lines=["oposs_vertiv_ups_output_load"],
    minimal_range=MinimalRange(
        lower=0,
        upper=100,
    ),
)

graph_output_power = Graph(
    name="oposs_vertiv_ups_output_power",
    title=Title("UPS Output Power (Watts)"),
    simple_lines=["oposs_vertiv_ups_output_power"],
)

graph_output_apparent_power = Graph(
    name="oposs_vertiv_ups_output_apparent_power",
    title=Title("UPS Output Apparent Power (VA)"),
    simple_lines=["oposs_vertiv_ups_output_apparent_power"],
)

graph_output_power_factor = Graph(
    name="oposs_vertiv_ups_output_power_factor",
    title=Title("UPS Power Factor"),
    simple_lines=["oposs_vertiv_ups_input_power_factor", "oposs_vertiv_ups_output_power_factor"],
    optional=["oposs_vertiv_ups_input_power_factor"],
)

graph_output_voltage = Graph(
    name="oposs_vertiv_ups_output_voltage",
    title=Title("Output Voltage"),
    simple_lines=["oposs_vertiv_ups_output_voltage"],
)

graph_output_current = Graph(
    name="oposs_vertiv_ups_output_current",
    title=Title("Output Current"),
    simple_lines=["oposs_vertiv_ups_output_current"],
)

graph_frequency = Graph(
    name="oposs_vertiv_ups_ups_frequency",
    title=Title("UPS Frequency"),
    simple_lines=["oposs_vertiv_ups_input_frequency", "oposs_vertiv_ups_output_frequency"],
    optional=["oposs_vertiv_ups_input_frequency"],
)

graph_voltage_comparison = Graph(
    name="oposs_vertiv_ups_voltage_comparison",
    title=Title("Input vs Output Voltage"),
    simple_lines=["oposs_vertiv_ups_input_voltage", "oposs_vertiv_ups_output_voltage"],
    optional=["oposs_vertiv_ups_input_voltage"],
)

graph_input_voltage_statistics = Graph(
    name="oposs_vertiv_ups_input_voltage_statistics",
    title=Title("Input Voltage Statistics"),
    simple_lines=["oposs_vertiv_ups_input_voltage", "oposs_vertiv_ups_input_voltage_max", "oposs_vertiv_ups_input_voltage_min"],
    optional=["oposs_vertiv_ups_input_voltage_max", "oposs_vertiv_ups_input_voltage_min"],
)

graph_input_current = Graph(
    name="oposs_vertiv_ups_input_current",
    title=Title("Input Current"),
    simple_lines=["oposs_vertiv_ups_input_current"],
)

graph_ambient_temperature = Graph(
    name="oposs_vertiv_ups_ambient_temperature",
    title=Title("Ambient Temperature"),
    simple_lines=["oposs_vertiv_ups_ambient_temperature"],
)


# ============================================================================
# Perfometers
# ============================================================================

perfometer_battery_charge = Perfometer(
    name="oposs_vertiv_ups_battery_charge",
    focus_range=FocusRange(
        lower=Closed(0),
        upper=Closed(100),
    ),
    segments=["oposs_vertiv_ups_battery_charge"],
)

perfometer_output_load = Perfometer(
    name="oposs_vertiv_ups_output_load",
    focus_range=FocusRange(
        lower=Closed(0),
        upper=Closed(100),
    ),
    segments=["oposs_vertiv_ups_output_load"],
)

perfometer_battery_temperature = Perfometer(
    name="oposs_vertiv_ups_battery_temperature",
    focus_range=FocusRange(
        lower=Closed(0),
        upper=Closed(50),
    ),
    segments=["oposs_vertiv_ups_battery_temperature"],
)

perfometer_ambient_temperature = Perfometer(
    name="oposs_vertiv_ups_ambient_temperature",
    focus_range=FocusRange(
        lower=Closed(0),
        upper=Closed(50),
    ),
    segments=["oposs_vertiv_ups_ambient_temperature"],
)
