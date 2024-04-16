from random import randint

class Player :
    name = ""
    level = 1
    health = 10
    defense = 10
    attack = 10
    speed = 10
    intelligence = 10
    luck = None
    inventory = []

    def attacking(self,eDefense) :
        if randint(1,100) <= 90 :
            return (self.attack * self.level) / eDefense * (randint(80,100)/100)
        else :
            return 0
    
    def magic(self,eDefense) :
        return ((self.intelligence * self.level)*0.8) / eDefense * (randint(50,80)/100)
    
    def useItem(self,item) :
        return self.inventory.pop(self.inventory.index(item))
    
    def run_away(escapable) :
        if escapable and randint(1,255) <= 230 :
            return True
        else :
            return False
    
    def __init__(self,givenName,bonusStats:list) -> None:
        self.name = givenName
        self.health = bonusStats.pop(0)
        self.defense = bonusStats.pop(0)
        self.attack = bonusStats.pop(0)
        self.speed = bonusStats.pop(0)
        self.intelligence = bonusStats.pop(0)