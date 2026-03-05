from dataclasses import dataclass


@dataclass
class RigidBody2D:
    x: float = 0.0
    y: float = 1.0
    vx: float = 0.0
    vy: float = 0.0
    angle: float = 0.0
    angular_velocity: float = 0.0
    mass: float = 1.0

    def apply_force(self, fx: float, fy: float, dt: float) -> None:
        self.vx += (fx / self.mass) * dt
        self.vy += (fy / self.mass) * dt

    def apply_torque(self, torque: float, dt: float) -> None:
        # Simplified rotational inertia model.
        self.angular_velocity += (torque / self.mass) * dt

    def integrate(self, dt: float) -> None:
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.angle += self.angular_velocity * dt
