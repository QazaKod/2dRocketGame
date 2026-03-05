from dataclasses import dataclass


@dataclass(frozen=True)
class ControlInput:
    thrust: float  # -1..1 along stick axis
    torque: float  # -1..1 rotation control


class StickController:
    def force_from_input(self, controls: ControlInput, stick_angle: float) -> tuple[float, float, float]:
        thrust_power = 14.0
        torque_power = 4.0

        # Apply thrust along the local X-axis approximation for simple demo.
        fx = controls.thrust * thrust_power
        fy = abs(controls.thrust) * 1.5  # small stabilization lift
        torque = controls.torque * torque_power
        return fx, fy, torque
