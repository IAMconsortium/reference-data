import pyam
import pytest
from pydantic import ValidationError

from reference_data import ReferenceData
from reference_data.core import SOURCES


@pytest.mark.parametrize("name", SOURCES)
def test_read_source(name):
    source = ReferenceData(name=name)
    assert isinstance(source.df, pyam.IamDataFrame)
    assert not source.df.empty
    assert source.license
    assert source.url.startswith("http")


def test_invalid_name():
    with pytest.raises(ValidationError):
        ReferenceData(name="unknown")
