import CharacterCollection
import MonsterCollection

class fightSystem :
    team = []
    enemyTeam = []
    order = []

    def speedOrder(self) :
        for i in self.team+self.enemyTeam :
            self.order.append(i)
        self.order.sort(reverse=True,key=str(type(self.team[0].speed)))
        print(self.order)
                
    
    def hitDetection(self) :
        damage = self.player.attacking(self.monster.defense)
        if damage > 0 :
            self.monster.health -= damage
            return damage
        else :
            return

    def visualization(self,command:str,what):
        if what in self.team :
            if command == "Attack" or command == "attack" :
                visDamage = self.hitDetection()
                if visDamage > 0 :
                    print(self.player.name+" hat "+self.monster.name,visDamage,"Schaden zugefügt!")
                else :
                    print(self.player.name+" hat verfehlt!")
        else :
            print("Damn")

    def __init__(self,figures:list) :
        for i in figures :
            if type(i) == CharacterCollection.Knight :
                self.team.append(i)
            else :
                self.enemyTeam.append(i)

    def takeOrder(self) :
        command = input("What do you wanna do? ")
        
    
run = fightSystem([CharacterCollection.Knight("Sir Fred",[0,0,0,1,0],1),CharacterCollection.Knight("Sir Fred",[0,0,0,2,0],1),MonsterCollection.Goblin(10)])
run.speedOrder()                  

