from core.game import Game
from player.stick_controller import ControlInput


def scripted_input(frame: int) -> ControlInput:
    if frame < 50:
        return ControlInput(thrust=0.8, torque=0.1)
    if frame < 100:
        return ControlInput(thrust=0.3, torque=-0.25)
    return ControlInput(thrust=0.0, torque=0.0)


def run_demo(frames: int = 180) -> None:
    game = Game(material_name="dirt")
    print("frame | x | y | vx | vy | state | material")
    for frame in range(frames):
        result = game.step(scripted_input(frame))
        if frame % 15 == 0:
            print(
                f"{frame:4d} | {result.x:5.2f} | {result.y:5.2f} | "
                f"{result.vx:5.2f} | {result.vy:5.2f} | {result.state:8s} | {result.material}"
            )


if __name__ == "__main__":
    run_demo()
