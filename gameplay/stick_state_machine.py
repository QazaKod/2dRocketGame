from enum import Enum


class StickState(str, Enum):
    GROUNDED = "grounded"
    AIRBORNE = "airborne"
    SLIDING = "sliding"
    STUCK = "stuck"


def resolve_state(is_grounded: bool, horizontal_speed: float, sink_amount: float) -> StickState:
    if not is_grounded:
        return StickState.AIRBORNE
    if sink_amount > 0.08:
        return StickState.STUCK
    if abs(horizontal_speed) > 2.0:
        return StickState.SLIDING
    return StickState.GROUNDED
