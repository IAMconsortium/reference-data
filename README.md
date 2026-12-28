# Reference data for energy systems & climate scenarios

[![license](https://img.shields.io/badge/License-MIT-blue)](https://github.com/IAMconsortium/reference-data/blob/main/LICENSE)
[![python](https://img.shields.io/badge/python-≥3.11,<3.15-blue?logo=python&logoColor=white)](https://github.com/IAMconsortium/scenariocompass)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/charliermarsh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pytest](https://img.shields.io/github/actions/workflow/status/IAMconsortium/reference-data/pytest.yml?logo=GitHub&label=pytest)](https://github.com/IAMconsortium/reference-data/actions/workflows/pytest.yml)

Copyright 2026 IIASA and the Scenario Compass Initiative (SCI)

This repository is licensed under the [MIT License](LICENSE).

## Overview

<a href="https://scenariocompass.org">
<img src="./docs/_static/SCI-logo-title.svg" width="400" align="right" alt="Scenario Compass Initiative logo" />
</a>

This package collects reference data for validation and analysis of Integrated-Assessment scenarios
as used by the Scenario Compass Initiative.

Visit https://scenariocompass.org for more information.

## Data sources

The processed datasets in `reference_data/data` are derived from third-party sources
and are released under the license of the original data (not the MIT license of the code).
The raw files are not tracked in this repository; the notebooks in `reference_data/raw`
document how each file is translated to the IAMC format.

### IEA World Energy Balances 2026

Total energy supply (TES) by source for the World, from the IEA Energy Statistics Data Browser
(downloaded on December 26, 2026). This package provides the primary energy supply
by source (biomass, coal, gas, hydro, nuclear, oil, other renewables) for 2010-2024 in EJ/yr
([`iea-energy-supply.ipynb`](reference_data/raw/IEA/iea-energy-supply.ipynb)).

> IEA (2026). *World Energy Balances* [Data set]. International Energy Agency.
> [https://www.iea.org/data-and-statistics/data-tools/energy-statistics-data-browser](https://www.iea.org/data-and-statistics/data-tools/energy-statistics-data-browser)

Released under the [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

```python
from reference_data import ReferenceData

iea = ReferenceData(name="IEA-2026")
iea.df  # a pyam.IamDataFrame
```

### Our World in Data energy use 2026

Primary energy consumption by country, in total and by source (coal, gas, oil, hydropower, nuclear, solar, wind),
from the Energy Institute Statistical Review of World Energy and Smil (2017),
with major processing by Our World in Data (downloaded on December 26, 2026).
This package provides the data for 2010-2025 in EJ/yr, converted from TWh/yr, for all countries
with full country names from `nomenclature.countries`, and the `World` total reported by OWID
([`owid-energy-use.ipynb`](reference_data/raw/OWID-energy-mix/owid-energy-use.ipynb)).

> Energy Institute - Statistical Review of World Energy (2026); Smil (2017) - with major processing by Our World in Data.
> "Primary energy consumption" [dataset]. Energy Institute, "Statistical Review of World Energy";
> Smil, "Energy Transitions: Global and National Perspectives" [original data].
> [https://ourworldindata.org/grapher/energy-mix](https://ourworldindata.org/grapher/energy-mix)

Released under the [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

```python
from reference_data import ReferenceData

owid = ReferenceData(name="OWID-2026")
owid.df  # a pyam.IamDataFrame
```

The notebook [`primary-energy-comparison.ipynb`](reference_data/data/primary-energy-comparison.ipynb)
compares the two datasets.

## Acknowledgement

<img src="./docs/_static/iamc-logo.png" width="200" align="right" alt="IAMC logo" />

This package and related tools build on the work by the <br />
[Integrated Assessment Modeling Consortium (IAMC)](https://www.iamconsortium.org).

The Scenario Compass Initiative is grateful for the generous support from the 
[Bezos Earth Fund](https://www.bezosearthfund.org) and the [FUTURA project](https://www.cmcc.it/projects/futura-future-of-climate-change-scenarios-of-the-earth-system-impacts-and-socio-economic-outcomes-for-assessment-and-and-society)
funded by the European Commission.

This package is developed and maintained by the [Scenario Services team](https://software.ece,iiasa.ac.at)
at the IIASA Energy, Climate, and Environment program. It is released under the [MIT License](LICENSE).
