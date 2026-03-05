from dataclasses import dataclass


@dataclass(frozen=True)
class SurfaceMaterial:
    name: str
    friction: float
    restitution: float
    sink_factor: float
    drag: float


DEFAULT_MATERIALS = {
    "rock": SurfaceMaterial("rock", friction=0.80, restitution=0.15, sink_factor=0.00, drag=0.00),
    "dirt": SurfaceMaterial("dirt", friction=0.65, restitution=0.05, sink_factor=0.12, drag=0.08),
    "ice": SurfaceMaterial("ice", friction=0.12, restitution=0.03, sink_factor=0.00, drag=0.01),
}
