"""Abstract Base Classes (Loader, Processor, Writer)"""

from abc import ABC, abstractmethod


class Loader(ABC):
    """Abstract base class for data loaders."""

    @abstractmethod
    def load(self):
        """Load data method."""
        pass


class Processor(ABC):
    """Abstract base class for data processors."""

    @abstractmethod
    def process(self, data):
        """Process data method."""
        pass


class Writer(ABC):
    """Abstract base class for data writers."""

    @abstractmethod
    def write(self, data):
        """Write data method."""
        pass
