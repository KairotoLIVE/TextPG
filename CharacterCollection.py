from random import randint
from math import floor

class Knight :
    name = ""
    level = 1
    health = 10
    defense = 10
    attack = 10
    speed = 10
    state = None
    intelligence = 10
    luck = None
    inventory = []

    def attacking(self,eDefense)->int :
        if randint(1,100) <= 90 :
            return floor((self.attack * self.level) / eDefense * (randint(80,100)/100))
        else :
            return 0
    
    def magic(self,eDefense) :
        return floor(((self.intelligence * self.level)*0.8) / eDefense * (randint(50,80)/100))
    
    def useItem(self,item) :
        if item in self.inventory :
            return self.inventory.pop(self.inventory.index(item))
    
    def run_away(escapable) :
        if escapable and randint(1,255) <= 230 :
            return True
        else :
            return False
    
    def __init__(self,givenName:str,bonusStats:list,levelIntake:int) -> None:
        self.name = givenName
        self.health += bonusStats.pop(0)
        self.defense += bonusStats.pop(0)
        self.attack += bonusStats.pop(0)
        self.speed += bonusStats.pop(0)
        self.intelligence = bonusStats.pop(0)
        self.level += levelIntake

class Healer :
    name = ""
    level = 1
    health = 11
    defense = 11
    attack = 8
    speed = 10
    state = None
    intelligence = 10
    luck = None
    cooldown = False

    def attacking(self,eDefense) :
        if randint(1,100) <= 85 :
            return floor((self.attack * self.level) / eDefense * (randint(85,100)/100))
        else :
            return 0

    def healing(self) :
        if self.cooldown :
            return floor((self.intelligence * self.level)/4 * (randint(70,90)/100))

    def holy_shield() :
        if randint(1,1024) <= 256 :
            return True

    def __init__(self,givenName:str,stats:list,levelIntake:int) -> None:
        self.name += givenName
        self.health += stats.pop(0)
        self.defense += stats.pop(0)
        self.attack += stats.pop(0)
        self.speed += stats.pop(0)
        self.intelligence += stats.pop(0)
        self.level += levelIntake
