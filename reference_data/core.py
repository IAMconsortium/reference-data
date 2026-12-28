from dataclasses import dataclass
from pathlib import Path

import pyam
from pydantic import BaseModel, PrivateAttr, field_validator

DATA_PATH = Path(__file__).parent / "data"


@dataclass(frozen=True)
class Source:
    """A reference dataset: the file in the `data` folder, its citation and license"""

    filename: str
    citation: str
    license: str
    url: str
    doi: str | None = None


SOURCES: dict[str, Source] = {
    "IEA-2026": Source(
        filename="IEA-2026-primary-energy-by-source.csv",
        citation="World Energy Balances. IEA (2026).",
        license="CC-BY 4.0",
        url=(
            "https://www.iea.org/data-and-statistics/data-tools/"
            "energy-statistics-data-browser?country=WORLD&fuel=Energy%20supply"
            "&indicator=TESbySource"
        ),
    ),
    "OWID-2026": Source(
        filename="OWID-2026-energy-use.csv",
        citation=(
            "Energy Institute - Statistical Review of World Energy (2026); "
            "Smil (2017) - with major processing by Our World in Data"
        ),
        license="CC-BY 4.0",
        url=(
            "https://ourworldindata.org/grapher/energy-mix"
            "?country=SRB%7EOWID_AFR%7EHRV&source=total&metric=total"
        ),
    ),
}


class ReferenceData(BaseModel):
    """Reference data from an external source in the IAMC format

    Parameters
    ----------
    name : str
        The name of a data source, i.e., a key of `SOURCES`.

    Examples
    --------
    >>> ReferenceData(name="IEA-2026").df
    <class 'pyam.core.IamDataFrame'> ...
    """

    name: str
    _df: pyam.IamDataFrame = PrivateAttr()

    @field_validator("name")
    @classmethod
    def name_in_sources(cls, name: str) -> str:
        if name not in SOURCES:
            raise ValueError(f"Unknown source '{name}', use one of {list(SOURCES)}")
        return name

    def model_post_init(self, __context) -> None:
        self._df = pyam.IamDataFrame(self.path)

    @property
    def path(self) -> Path:
        return DATA_PATH / SOURCES[self.name].filename

    @property
    def citation(self) -> str:
        return SOURCES[self.name].citation

    @property
    def license(self) -> str:
        return SOURCES[self.name].license

    @property
    def url(self) -> str:
        return SOURCES[self.name].url

    @property
    def doi(self) -> str | None:
        return SOURCES[self.name].doi

    @property
    def df(self) -> pyam.IamDataFrame:
        return self._df
