from core.game import Game
from player.stick_controller import ControlInput


def test_game_steps_without_errors() -> None:
    game = Game(material_name="rock")
    result = None
    for _ in range(120):
        result = game.step(ControlInput(thrust=0.5, torque=0.0))

    assert result is not None
    assert result.material == "rock"
    assert isinstance(result.state, str)


if __name__ == "__main__":
    test_game_steps_without_errors()
    print("ok")
