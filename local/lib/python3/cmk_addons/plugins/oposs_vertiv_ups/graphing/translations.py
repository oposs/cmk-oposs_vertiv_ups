# Copyright (C) 2026 Manuel Oetiker <manuel@oetiker.ch>
# License: GNU General Public License v2

"""
Metric translations for the Vertiv/Liebert UPS plugin.

Up to version 1.0.1 the checks wrote metrics without a prefix, for example
"output_load". Several of those names are also defined by Checkmk itself.
The metrics now carry the prefix "oposs_vertiv_ups_"; these translations map
the RRD files written under the old names to the new ones, so the graph
history is kept.
"""

from cmk.graphing.v1 import translations

translation_oposs_vertiv_ups = translations.Translation(
    name="oposs_vertiv_ups",
    check_commands=[
        translations.PassiveCheck("vertiv_ups_battery"),
        translations.PassiveCheck("vertiv_ups_power"),
        translations.PassiveCheck("vertiv_ups_environment"),
    ],
    translations={
        "battery_charge": translations.RenameTo("oposs_vertiv_ups_battery_charge"),
        "battery_temperature": translations.RenameTo("oposs_vertiv_ups_battery_temperature"),
        "battery_runtime": translations.RenameTo("oposs_vertiv_ups_battery_runtime"),
        "battery_voltage": translations.RenameTo("oposs_vertiv_ups_battery_voltage"),
        "battery_current": translations.RenameTo("oposs_vertiv_ups_battery_current"),
        "output_load": translations.RenameTo("oposs_vertiv_ups_output_load"),
        "output_power": translations.RenameTo("oposs_vertiv_ups_output_power"),
        "output_voltage": translations.RenameTo("oposs_vertiv_ups_output_voltage"),
        "output_current": translations.RenameTo("oposs_vertiv_ups_output_current"),
        "output_frequency": translations.RenameTo("oposs_vertiv_ups_output_frequency"),
        "output_apparent_power": translations.RenameTo("oposs_vertiv_ups_output_apparent_power"),
        "output_power_factor": translations.RenameTo("oposs_vertiv_ups_output_power_factor"),
        "output_apparent_power_rating": translations.RenameTo("oposs_vertiv_ups_output_apparent_power_rating"),
        "input_voltage": translations.RenameTo("oposs_vertiv_ups_input_voltage"),
        "input_voltage_max": translations.RenameTo("oposs_vertiv_ups_input_voltage_max"),
        "input_voltage_min": translations.RenameTo("oposs_vertiv_ups_input_voltage_min"),
        "input_current": translations.RenameTo("oposs_vertiv_ups_input_current"),
        "input_frequency": translations.RenameTo("oposs_vertiv_ups_input_frequency"),
        "input_power_factor": translations.RenameTo("oposs_vertiv_ups_input_power_factor"),
        "input_blackout_count": translations.RenameTo("oposs_vertiv_ups_input_blackout_count"),
        "ambient_temperature": translations.RenameTo("oposs_vertiv_ups_ambient_temperature"),
    },
)
