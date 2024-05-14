from random import randint
from math import floor

class BlueSlime :
    id = 0
    name = "Blue Slime"
    level = 1
    health = 4
    defense = 6
    attack = 4
    speed = 4
    state = None
    intelligence = None

    def attacking(self, eDefense) :
        if randint(1,100) <= 90 :
            return floor((self.attack * self.level) / eDefense * (randint(70,100)/100))
        else :
            return 0

    def absorb(self, eDefense) :
        if randint(1,128) <=90 :
            return floor((self.attack * (self.level/2)) / eDefense * (randint(90,110)))
        else :
            return 0
        
    def __init__(self,levelIntake:int) :
        for i in range(1,levelIntake+1) :
            if i == 1 :
                continue
            else :
                self.health += 1
                self.health += 2
                self.attack += 1
                self.speed += 1

class Goblin :
    id = 1
    name = "Goblin"
    level = 1
    health = 5
    defense = 3
    attack = 6
    speed = 4
    state = None
    intelligence = None

    def attacking(self,eDefense) :
        if randint(1,100) <= 90 :
            return floor((self.attack * self.level) / eDefense * (randint(90,100)))
        else :
            return 0

    def stab(self, eDefense) :
        if randint(1,255) <= 80 :
            return floor((self.attack * self.level) / eDefense * (randint(95,150)))

    def __init__(self,levelIntake:int) :
        for i in range(1,levelIntake+1) :
            if i == 1 :
                continue
            else :
                self.health += 1
                self.health += 1
                self.attack += 2
                self.speed += 1
