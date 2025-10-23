"""Mini Pipeline - A data processing framework."""

from .base import Loader, Processor, Writer
from .csv_loader import CSVLoader
from .pipeline import Pipeline
from .processors import FilterHighValueCustomers, PointsMultiplier
from .writer import ConsoleWriter

__all__ = [
    "Loader",
    "Processor",
    "Writer",
    "CSVLoader",
    "FilterHighValueCustomers",
    "PointsMultiplier",
    "ConsoleWriter",
    "Pipeline",
]
