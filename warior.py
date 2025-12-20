class Character:
    def __init__(self, name, health):
        self.__name = name
        self.__health = max(0, health)

    def attack(self):
     pass

    def take_damage(self, amount):
        if amount < 0:
            return
        self.__health -= amount
        if self.__health < 0:
            self.__health = 0

    def is_alive(self):
        return self.__health > 0

    def get_health(self):
        return self.__health

    def get_name(self):
        return self.__name


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=150)

    def attack(self):
        print(f"{self.get_name()} атакує мечем!")


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=80)

    def attack(self):
        print(f"{self.get_name()} атакує магією!")

warrior = Warrior("Артур")
mage = Mage("Мерлін")

warrior.attack()
mage.attack()

mage.take_damage(50)
print(mage.get_health())   # 30
mage.take_damage(100)
print(mage.get_health())   # 0
print(mage.is_alive())     # False





