"""STUDENT FILE #1 -- Your class blueprints.

This is where YOU write code. Each class below is a small, complete,
working example -- edit them, rename them, copy them, break them, fix
them. When you think you are done, run:

    python check_my_class.py

Two rules for this file:
1. Classes only: define subclasses and their behavior. Do NOT create
   the game here, and do NOT store starting coordinates in the class --
   coordinates are assigned in game_config.py.
2. Never mutate the world yourself: your methods RECEIVE a read-only
   ``view`` and RETURN an Action. The engine does the moving and hitting.
"""

from engine.actions import AttackAction, MoveAction, SpeakAction, WaitAction
from engine.base_classes import Hero, NPC, Villain


class BraveKnight(Hero):
    """Your player character.

    Heroes do not need an ``act()`` method -- the engine translates your
    WASD/space keys for you. Customize the name and stats here:

        super().__init__(NAME, x, y, hp=HEALTH, attack_power=DAMAGE)
        hp clamps to [1, 200]; attack_power clamps to [0, 40] (loudly!).
    """

    def __init__(self, x: int, y: int):
        super().__init__("Sir Ada", x, y, hp=25, attack_power=6)

    def symbol(self) -> str:
        return "🛡️"


class Slime(Villain):
    """A classic beginner villain: chase the Hero, attack when adjacent.

    The three lines of ``act()`` below are the heart of villain AI:
        1. ask the view WHERE the hero is relative to you,
        2. decide what you WANT to do,
        3. RETURN an Action -- never move yourself!
    """

    def __init__(self, x: int, y: int):
        super().__init__("Slime", x, y, hp=10, attack_power=3)

    def act(self, view):
        dx, dy = view.get_direction_toward_hero(self)
        if view.distance_to_hero(self) == 1:
            return AttackAction(dx, dy)  # adjacent: strike!
        return MoveAction(dx, dy)        # otherwise: creep closer.

    def symbol(self) -> str:
        return "🟢"


class Elder(NPC):
    """A friendly character who says something when you bump into them.

    NPCs have no hp and never take turns. Bumping an NPC opens dialogue
    and FREEZES the villains for that turn -- a safe moment to read.
    """

    def __init__(self, x: int, y: int):
        super().__init__("Elder Maple", x, y)

    def interact(self, view):
    return SpeakAction(
        "Two slimes now guard this grove, traveler. They strike only when close "
        "-- keep your back to a corner!"
    )

    def symbol(self) -> str:
        return "🧙"


class Shadow(Villain):
    """A genin's first summon: new stats, borrowed behavior."""

    def __init__(self, x: int, y: int):
        super().__init__("Shadow", x, y, hp=15, attack_power=4)

    def act(self, view):
        dx, dy = view.get_direction_toward_hero(self)
        if view.distance_to_hero(self) == 1:
            return AttackAction(dx, dy)   # adjacent: strike from the dark!
        return MoveAction(dx, dy)         # otherwise: drift closer.

    def symbol(self) -> str:
        return "👥"

    
class CowardGoblin(Slime):
    """A Slime that runs when the fight turns bad."""

    def __init__(self, x, y):
        super().__init__(x, y)          # Slime's stats, inherited
        self.name = "Coward Goblin"     # a name of its own

    def act(self, view):
        if self.hp * 2 < self.max_hp:   # wounded: flee!
            dx, dy = view.get_direction_toward_hero(self)
            return MoveAction(-dx, -dy)
        return super().act(view)        # brave: Slime's chase & bite

    def symbol(self) -> str:
        return "👺"

    
class Mimic(Slime):
    """A box that is more than it appears."""

    def __init__(self, x, y):
        super().__init__(x, y)          # Slime's chase, inherited
        self.name = "Suspicious Box"
        self.max_hp = 30                # the box is tougher than a slime
        self.hp = 30

    def symbol(self):
        if self.hp == self.max_hp:      # pristine: still just a box
            return "📦"
        return "👹"                      # disturbed: the truth comes out

    def act(self, view):
        if self.hp == self.max_hp:      # pristine: wait, innocently
            return WaitAction()
        return super().act(view)        # disturbed: Slime's chase & bite


class Golem(Villain):
    def __init__(self, x: int, y: int):
        super().__init__("Stone Golem", x, y, hp=50, attack_power=4)

    def symbol(self):
        return "🪨"
    
    def act(self, view):
        return WaitAction()