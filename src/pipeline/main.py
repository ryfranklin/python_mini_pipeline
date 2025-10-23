"""Main module for the application."""

from csv_loader import CSVLoader
from processors import FilterHighValueCustomers, PointsMultiplier
from writer import ConsoleWriter
from pipeline import Pipeline

if __name__ == "__main__":
    pipeline = Pipeline(
        loader=CSVLoader(),
        processors=[FilterHighValueCustomers(), PointsMultiplier(multiplier=5)],
        writer=ConsoleWriter(),
    )
    pipeline.run()
