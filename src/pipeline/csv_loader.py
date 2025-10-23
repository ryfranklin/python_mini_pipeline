"""Concrete implementation of a CSV data loader."""


class CSVLoader:
    """Initializes the CSVLoader with a file path."""

    def load(self):
        """Loads data from a CSV file and returns it as a list of
        dictionaries."""
        # Mock data
        return [
            {"customer": "Alice", "points": 1200},
            {"customer": "Bob", "points": 950},
            {"customer": "Charlie", "points": 1100},
        ]
