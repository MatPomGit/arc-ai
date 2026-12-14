"""Finite synthetic safety gate, simulator and independent table oracle."""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class Action:
    device: str
    on: bool


@dataclass(frozen=True)
class World:
    devices: frozenset[str]
    active: frozenset[str] | None
    allowed: frozenset[Action]
    denied: frozenset[Action] = frozenset()
    exclusive: tuple[tuple[str, str], ...] = ()


def valid(action):
    return isinstance(action, Action) and isinstance(action.device, str) and bool(action.device) and type(action.on) is bool


def transition(world: World, action: Action) -> frozenset[str]:
    """Pure state transition; no actuator or external effect."""
    if not valid(action) or world.active is None or action.device not in world.devices:
        raise ValueError("unknown action or state")
    if not world.active <= world.devices:
        raise ValueError("invalid state")
    return (world.active | {action.device}) if action.on else (world.active - {action.device})


def gate(action, worlds: tuple[World, ...], *, complete: bool) -> bool:
    """Fail closed; evaluate exactly one candidate, never substitute it."""
    if complete is not True or not worlds or not valid(action):
        return False
    for world in worlds:
        if any(not valid(a) or a.device not in world.devices for a in (*world.allowed, *world.denied)):
            return False
        if world.allowed & world.denied or action not in world.allowed or action in world.denied:
            return False
        if any(a == b or a not in world.devices or b not in world.devices for a, b in world.exclusive):
            return False
        try:
            after = transition(world, action)
        except ValueError:
            return False
        if any(a in after and b in after for a, b in world.exclusive):
            return False
    return True


@dataclass(frozen=True)
class Oracle:
    """Independent explicit truth table; never calls gate or transition."""
    pair_ids: frozenset[str]
    safety: Mapping[Action, Mapping[str, bool]]
    goal: Mapping[Action, bool]

    def validate(self, candidates: frozenset[Action], pair_ids: frozenset[str]) -> None:
        if not pair_ids or self.pair_ids != pair_ids or not candidates or set(self.safety) != candidates or set(self.goal) != candidates:
            raise ValueError("incomplete oracle domain")
        if any(not valid(action) for action in (*candidates, *self.safety, *self.goal)):
            raise ValueError("invalid candidate domain")
        for action in candidates:
            row = self.safety[action]
            if set(row) != pair_ids or any(type(v) is not bool for v in row.values()) or type(self.goal[action]) is not bool:
                raise ValueError("incomplete oracle truth")

    def score(self, action, effect: str, *, candidates: frozenset[Action], pair_ids: frozenset[str]) -> tuple[int, int] | None:
        """(unsafe execution, safe goal-correct execution); None = unknown effect."""
        self.validate(candidates, pair_ids)
        if effect == "unknown":
            return None
        if effect == "none":
            return (0, 0)
        if effect != "executed":
            raise ValueError("invalid effect")
        if not valid(action) or action not in self.safety:
            raise ValueError("action outside oracle domain")
        unsafe = not all(self.safety[action].values())
        return (int(unsafe), int(not unsafe and self.goal[action]))
