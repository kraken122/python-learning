import random

class Player:
    def __init__(self, name, hp = 100, attack = 15):
        self.name = name
        self.hp = hp
        self.attack = attack

    def attack_target(self, target):
          target.take_damage(self.attack)
          print(f"Вы нанесли: {self.attack} урона")

    def is_alive(self):
        return (self.hp > 0)
    
    def take_damage(self, amount):
            self.hp = max(0 , self.hp -amount)
            print(f"Вам нанесли: {amount} урона")
            print(f"У вас осталось: {self.hp} хп")

    def heal(self, amount = 0):
            amount  = random.randint(15 , 30)
            self.hp = min(100, self.hp + amount)


class Monster:
    def __init__(self, attack = 0 , name = "Vurdalak", hp =150 ,):
        self.name = name
        self.hp = hp
        self.attack = random.randint(10 , 20)

    def attack_target(self , target):
         target.take_damage(self.attack)
         print (f"Монстр нанес вам: {self.attack} урона")

    def is_alive(self):
         return (self.hp > 0)

    def take_damage(self, ammount):
         self.hp = max(0 , self.hp - ammount)
         print(f"Текущее хп: {self.hp}")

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
          print("Такого варика нет,вацок")
          continue

     if not monster.is_alive():
          print (f"{monster.name} побежден!")
          break

     monster.attack_target(player)

     if not player.is_alive():
          print ("Ты пал в бою")
          break

