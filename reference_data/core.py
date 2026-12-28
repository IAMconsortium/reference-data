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
    "CEDS-2025": Source(
        filename="CEDS-2025-key-species-emissions.csv",
        citation=(
            "Hoesly, R., et al. (2025). CEDS (Version v2025.03.18). "
            "Zenodo. https://doi.org/10.5281/zenodo.15059443"
        ),
        license="CC-BY 4.0",
        url="https://doi.org/10.5281/zenodo.15059443",
        doi="10.5281/zenodo.15059443",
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
    >>> ReferenceData(name="CEDS-2025").df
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
