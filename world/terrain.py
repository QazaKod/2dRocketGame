import math
from dataclasses import dataclass


@dataclass(frozen=True)
class TerrainPoint:
    height: float
    slope: float


class Terrain:
    """Simple procedural ground: sinusoidal profile."""

    def sample(self, x: float) -> TerrainPoint:
        height = 0.4 * math.sin(x * 0.5)
        slope = 0.2 * math.cos(x * 0.5)
        return TerrainPoint(height=height, slope=slope)
