import pandas as pd
import pyam
import pytest
from pydantic import ValidationError

from reference_data import ReferenceData, core


@pytest.fixture
def source(tmp_path, monkeypatch):
    pyam.IamDataFrame(
        pd.DataFrame({"region": ["World"], 2010: [1.0], 2020: [2.0]}),
        model="m", scenario="s", variable="Primary Energy", unit="EJ/yr"
    ).to_csv(tmp_path / "test.csv")
    monkeypatch.setattr(core, "DATA_PATH", tmp_path)
    monkeypatch.setitem(
        core.SOURCES,
        "test-2026",
        core.Source(
            filename="test.csv",
            citation="Citation",
            license="CC-BY 4.0",
            url="https://example.com",
        ),
    )


def test_read_df(source):
    ref = ReferenceData(name="test-2026")
    assert isinstance(ref.df, pyam.IamDataFrame)
    assert ref.df.region == ["World"]
    assert (ref.citation, ref.license, ref.doi) == ("Citation", "CC-BY 4.0", None)


def test_invalid_name():
    with pytest.raises(ValidationError):
        ReferenceData(name="unknown")
