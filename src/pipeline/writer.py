"""Console or file writer classes."""


class ConsoleWriter:
    """Writes output to the console."""

    def write(self, data: str) -> None:
        """Writes data to the console."""
        for d in data:
            print(f"{d['customer']}: {d['points']} points")
