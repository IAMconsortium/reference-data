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

### CEDS v2025.03.18

Surface flux data by species, country, sector, and fuel produced by the March 18, 2025 release
of the Community Emissions Data System (CEDS), with time series from 1750 to 2023.
This package provides the CO2 emissions by country and sector for 2010-2023 in Mt CO2/yr,
parsed from `CO2_CEDS_estimates_by_country_sector_v_2025_03_18.csv` in the archive `CEDS_v_2025_03_18_aggregate.zip`
([`ceds-co2-emissions.ipynb`](reference_data/raw/CEDS/ceds-co2-emissions.ipynb)).
The CEDS sectors are mapped to the `Emissions|CO2|*` variables of the common-definitions,
including international bunkers and the aggregates `Emissions|CO2|Energy`
and `Emissions|CO2|Energy and Industrial Processes`.
Country codes are mapped to full country names using `nomenclature.countries`;
emissions not attributed to any country (international shipping and aviation) are reported
as the region `International`.

> Hoesly, R., Smith, S. J., Ahsan, H., Prime, N., O'Rourke, P., Crippa, M., Klimont, Z., Guizzardi, D.,
> Feng, L., Harkins, C., McDonald, B., & Wang, S. (2025).
> *CEDS v_2025_03_18 Aggregate Data* [Data set]. Zenodo.
> [https://doi.org/10.5281/zenodo.15059443](https://doi.org/10.5281/zenodo.15059443)

Released under the [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

```python
from reference_data import ReferenceData

ceds = ReferenceData(name="CEDS-2025")
ceds.df  # a pyam.IamDataFrame
```

## Acknowledgement

<img src="./docs/_static/iamc-logo.png" width="200" align="right" alt="IAMC logo" />

This package and related tools build on the work by the <br />
[Integrated Assessment Modeling Consortium (IAMC)](https://www.iamconsortium.org).

The Scenario Compass Initiative is grateful for the generous support from the 
[Bezos Earth Fund](https://www.bezosearthfund.org) and the [FUTURA project](https://www.cmcc.it/projects/futura-future-of-climate-change-scenarios-of-the-earth-system-impacts-and-socio-economic-outcomes-for-assessment-and-and-society)
funded by the European Commission.

This package is developed and maintained by the [Scenario Services team](https://software.ece,iiasa.ac.at)
at the IIASA Energy, Climate, and Environment program. It is released under the [MIT License](LICENSE).
