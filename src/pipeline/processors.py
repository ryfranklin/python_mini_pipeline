"""Transformers Processors. (e.g., Filter, Aggregate, etc.)"""


class FilterHighValueCustomers:
    """Filters customers with points above a certain threshold."""

    def process(self, data):
        """Assumes data is a list of dicts with a 'points' key."""
        return [d for d in data if d["points"] >= 100]


class PointsMultiplier:
    """Multiplies customer points by a specified multiplier."""

    def __init__(self, multiplier):
        self.multiplier = multiplier

    def process(self, data):
        """Multiplies the points of each customer by a given multiplier."""
        for d in data:
            d["points"] *= self.multiplier
        return data
