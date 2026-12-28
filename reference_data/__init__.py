from importlib.metadata import PackageNotFoundError, version

from reference_data.core import ReferenceData

try:
    __version__ = version("reference-data")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0.0.0"

__all__ = ["ReferenceData", "__version__"]
