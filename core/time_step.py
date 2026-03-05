from dataclasses import dataclass


@dataclass(frozen=True)
class TimeStep:
    """Fixed-step time configuration for deterministic updates."""

    fixed_dt: float = 1.0 / 60.0

    def fixed_steps_for(self, delta_time: float) -> int:
        return max(0, int(delta_time / self.fixed_dt))
