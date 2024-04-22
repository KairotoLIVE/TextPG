import CharacterCollection
import MonsterCollection
import inspect

class fightSystem :
    team = []
    enemyTeam = []
    order = []

    def speedOrder(self) :
        for i in self.team+self.enemyTeam :
            self.order.append(i)
            while True :
                no_fix = 0
                for i in range(0,len(self.order)-1):
                    if self.order[i].speed >= self.order[i+1].speed :
                        no_fix += 1
                    else :
                        self.order.insert(i+1,self.order.pop(i))
                if no_fix == len(self.order)-1 :
                    break
        for i in self.order:
            print(i.speed)
        
    def hitDetection(self,player,monster) :
        damage = player.attacking(monster.defense)
        if damage > 0 :
            monster.health -= damage
            return damage
        else :
            return 0

    def visualization(self,command:str,player:object,monster):
        if player in self.team :
            if command == "Attack" or command == "attack" :
                visDamage = self.hitDetection(player,monster)
                if visDamage > 0 :
                    print(player.name+" hat "+monster.name,visDamage,"Schaden zugefügt!")
                else :
                    print(player.name+" hat verfehlt!")
        else :
            print("Damn")

    def __init__(self,figures:list) :
        for i in figures :
            if type(i) in tuple(x[1] for x  in inspect.getmembers(CharacterCollection,inspect.isclass)) :
                self.team.append(i)
            else :
                self.enemyTeam.append(i)

    def takeOrder(self) :
        for i in self.order :
            if type(i) in tuple(x[1] for x  in inspect.getmembers(CharacterCollection,inspect.isclass)) :
                command = input("What do you wanna do? ")
                self.visualization(command,i,self.enemyTeam[0])
        
    
run = fightSystem([CharacterCollection.Healer("Sir Fed",[0,0,0,1,0],1),CharacterCollection.Knight("Sir Fred",[0,0,0,2,0],1),MonsterCollection.Goblin(10),MonsterCollection.Goblin(14),MonsterCollection.Goblin(8)])              
run.speedOrder()
run.takeOrder()
