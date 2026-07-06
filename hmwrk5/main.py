class Character:
    def __init__(self, name: str, max_hp: int):
        self.name = name
        self.max_hp = max_hp
        self._hp = max_hp

    @property
    def hp(self) -> int:
        return self._hp

    def take_damage(self, amount: int) -> None:
        self._hp = max(0, self._hp - amount)

    def heal(self, amount: int) -> None:
        self._hp = min(self.max_hp, self._hp + amount)

    def is_alive(self) -> bool:
        return self._hp > 0
    

hero = Character("Knight", 100)

print(hero.hp)

hero.take_damage(30)
print(hero.hp)

hero.heal(20)
print(hero.hp)

hero.heal(50)
print(hero.hp)

hero.take_damage(150)
print(hero.hp)

print(hero.is_alive())