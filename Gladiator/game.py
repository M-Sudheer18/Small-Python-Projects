import time


class WeaponBreakerError(Exception):
    pass
class Gladiator:
    arena_population = 0

    class Weapon:
        def __init__(self, name, damage):
            self.name = name
            self.damage = damage
            self.durability = 2

    def __init__(self, name, weapon_name, damage):
        self.name = name
        self.hp = 100
        self.weapon = self.Weapon(weapon_name, damage)
        Gladiator.arena_population += 1

    def attack(self, target):
        if self.weapon.durability <= 0:
            raise WeaponBreakerError()

        time.sleep(2)

        print(f" {self.name} attacks {target.name} with {self.weapon.name}")
        target.hp -= self.weapon.damage
        self.weapon.durability -= 1
        print(f"HIT! {target.name} HP: {target.hp}")

class Warrior(Gladiator):
    def __init__(self, name, weapon_name, damage):
        super().__init__(name, weapon_name, damage)

    def attack(self, target):
        try:
            return super().attack(target)
        except WeaponBreakerError:
            time.sleep(2)
            print(f"OH NO {self.weapon.name} has Broken")
            print(f"{self.name} punches {target.name} (-5 HP)")
            target.hp -= 5

def run_game():
    hero = Warrior("Hercules", "Spear", 15)
    enemy = Gladiator("Beast", "Claws", 10)
    print(f"-- Battle starts! Fighters: Hero: {hero.name}, Enemy: {enemy.name}")
    print(f"No.of Gladiators in arena: {Gladiator.arena_population}")

    while hero.hp > 0 and enemy.hp > 0:
        input("\n Press Enter to Fight..")
        hero.attack(enemy)
        if enemy.hp > 0:
            try:
                enemy.attack(hero)
            except WeaponBreakerError:
                print(f"{enemy.name}'s Claws are Broken! They run away..")

    if hero.hp > 0:
        print(f"\n Hero Wins")
    else:
        print(f"\n Game Over")

run_game()