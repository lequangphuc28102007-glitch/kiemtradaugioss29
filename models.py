from abc import ABC, abstractmethod


class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseCharacter):
            return NotImplemented
            
        return self.base_hp + other.base_hp


class MagicalStance:
    def attack_enemy(self):
        return 150.0


class Warrior(BaseCharacter):
    def __init__(self, strength: int, base_hp: int):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5


class Spellblade(MagicalStance, Warrior):
    def attack_enemy(self):
        physical = Warrior.attack_enemy(self)
        magic = MagicalStance.attack_enemy(self)
        return physical + magic


class VolcanoZone:

    def activate_buff(self, character):
        bonus = 50

        if hasattr(character, "strength"):
            character.strength += 10
            bonus += 20

        print(f"[VolcanoZone] Buff kích hoạt +{bonus} sức mạnh môi trường!")
        return bonus


def apply_battleground_effect(environment, character):
    return environment.activate_buff(character)

