# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### New

### Changed

### Fixed

## 2.0.1 - 2026-12-10

### Changed

- Every release now reaches the plugin's page oposs-vertiv-ups on the Checkmk Exchange (exchange.checkmk.com) on its own; until now it was uploaded by hand and could lag behind GitHub. Checkmk reviews each upload before the Exchange shows it.

### Fixed

- The screenshot at the top of README.md showed as a broken image, because its link pointed at a GitHub upload whose access had expired. The picture is now part of the repository.

## 2.0.0 - 2026-12-08

### Changed

- All metrics, graphs and perfometers are renamed with the prefix `oposs_vertiv_ups_`, for example `output_load` becomes `oposs_vertiv_ups_output_load`. Checkmk 2.4 defines `output_load`, `output_power`, `input_voltage` and `battery_current` itself, and Checkmk 3.0 refuses to load a package that redefines them. Translations keep the existing graph history, but dashboards, reports and rules that name a metric need the new name.

### Fixed

- On a UPS that only answers the standard UPS MIB (RFC1628), battery voltage, input and output frequency and output current showed ten times the real value, for example "Output frequency: 500.0 Hz", which set the Power service to CRIT.
- A value the UPS sends that is not a number now shows as unavailable instead of 0. Battery charge and output load then turn the service UNKNOWN; before, a broken reading showed "Output load: 0%".
- On a UPS that only answers the standard UPS MIB, the Power service now reports bypass operation. Before, it read only the Liebert output source.
- A battery or inlet air temperature of 0 °C or below is now shown and checked against its levels. Before, the battery temperature disappeared from the Battery service at 0 °C, and the Environment service turned UNKNOWN.

## 1.0.1 - 2025-11-14
### Changed
- fix GitHub Url
- Build Checkmk Version

## 1.0.0 - 2025-11-14
### New
- Initial release of OPOSS Vertiv/Liebert UPS monitoring plugin for Checkmk
- SNMP-based monitoring with 52+ OIDs tracked
- Three monitoring services: Battery, Power, and Environment
- Intelligent fallback from Liebert enterprise OIDs to RFC1628 standard OIDs
- Comprehensive alarm monitoring (9 alarm conditions)
- Regional configuration support for voltage and frequency thresholds
- Rich graphing with metrics, graphs, and perfometers


