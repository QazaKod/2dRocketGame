from dataclasses import dataclass

from core.time_step import TimeStep
from gameplay.stick_state_machine import resolve_state
from physics.ground_physics import DEFAULT_MATERIALS
from physics.rigid_body_2d import RigidBody2D
from player.stick_controller import ControlInput, StickController
from world.terrain import Terrain


@dataclass
class FrameResult:
    x: float
    y: float
    vx: float
    vy: float
    state: str
    material: str


class Game:
    def __init__(self, material_name: str = "dirt") -> None:
        self.time_step = TimeStep()
        self.body = RigidBody2D()
        self.controller = StickController()
        self.terrain = Terrain()
        self.material = DEFAULT_MATERIALS[material_name]
        self.gravity = -9.81

    def step(self, controls: ControlInput) -> FrameResult:
        dt = self.time_step.fixed_dt
        fx, fy, torque = self.controller.force_from_input(controls, self.body.angle)

        # Gravity + player forces.
        self.body.apply_force(fx, fy + self.gravity * self.body.mass, dt)
        self.body.apply_torque(torque, dt)
        self.body.integrate(dt)

        terrain_point = self.terrain.sample(self.body.x)
        sink_amount = 0.0
        grounded = self.body.y <= terrain_point.height

        if grounded:
            sink_amount = max(0.0, (terrain_point.height - self.body.y) * self.material.sink_factor)
            self.body.y = terrain_point.height - sink_amount

            # Surface response (friction + restitution + drag).
            self.body.vx *= max(0.0, 1.0 - self.material.friction * dt - self.material.drag * dt)
            self.body.vy = abs(self.body.vy) * self.material.restitution

        state = resolve_state(grounded, self.body.vx, sink_amount)
        return FrameResult(self.body.x, self.body.y, self.body.vx, self.body.vy, state.value, self.material.name)
