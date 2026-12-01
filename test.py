class Weapon:
    def __init__(self, name: str, damage: int) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Weapon name cannot be empty")
        if isinstance(damage, bool) or not isinstance(damage, int) or damage <= 0:
            raise ValueError("Damage must be a positive integer")
        self._name: str = name.strip()
        self._damage: int = damage

    @property
    def name(self) -> str:
        return self._name

    @property
    def damage(self) -> int:
        return self._damage


class Squad:
    def __init__(self, leader: str) -> None:
        self._leader: str = leader
        self._armory: list[Weapon] = []

    @property
    def armory(self) -> tuple[Weapon, ...]:
        return tuple(self._armory)

    def equip(self, weapon: Weapon) -> None:
        if not isinstance(weapon, Weapon):
            raise TypeError("Must equip a Weapon instance")
        self._armory.append(weapon)

    def total_damage(self) -> int:
        return sum(w.damage for w in self._armory)