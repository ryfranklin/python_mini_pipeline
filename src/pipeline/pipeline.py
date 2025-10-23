"""Pipeline module for data processing."""


class Pipeline:
    """A class representing a data processing pipeline."""

    def __init__(self, loader, processors, writer):
        """
        Initialize the Pipeline with a data loader, a list of processors,
        and a data writer.

        :param loader: A callable that loads data.
        :param processors: A list of callables that process data.
        :param writer: A callable that writes data.
        """
        self.loader = loader
        self.processors = processors
        self.writer = writer

    def run(self):
        """Run the data processing pipeline."""
        data = self.loader.load()
        for p in self.processors:
            data = p.process(data)
        self.writer.write(data)
