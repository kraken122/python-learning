import random

class Character:
     def __init__(self, name, hp, attack):
          self.name = name
          self.hp = hp
          self.attack = attack

     def attack_target(self, target):
          target.take_damage(self.attack)
          print(f"{self.name} бьёт {target.name} и наносит {self.attack} урона!")

     def is_alive(self):
          return (self.hp > 0)

     def take_damage(self, amount):
          self.hp = max(0, self.hp - amount)
          print(f"У {self.name} осталось {self.hp} HP")

     
class Player(Character):
     def __init__(self, name, hp = 100, attack = 15):
          super().__init__( name, hp , attack)
     def heal(self, amount = None):
          if amount is None:
               amount = random.randint(30,40)
          self.hp = min(100, self.hp + amount)
          print(f"{self.name} лечится на {amount}. ХП: {self.hp}")



class Monster(Character):
     def __init__(self, name = "Вурдалак", hp = 150, attack = None):
          super().__init__(name, hp, attack if attack is not None else random.randint(10, 20))


player = Player("John")
monster = Monster()

def attack():
     player.attack_target(monster)

def heal():
     player.heal()

while True:
     print("1: Ударить монстра")
     print("2: Вылечиться")
     print("3: Выход")
     choice = input("Выберите действие: ")

     if choice == "1": attack()
     elif choice == "2": heal()
     elif choice == "3": break
     else:
          print("Такого варианта нет, попробуйте другой")
          continue

     if not monster.is_alive():
          print (f"{monster.name} побежден!")
          break

     monster.attack_target(player)

     if not player.is_alive():
          print ("Ты пал в бою")
          break

