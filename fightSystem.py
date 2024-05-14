import CharacterCollection
import MonsterCollection
import inspect

class fightSystem :
    team = []
    enemyTeam = []
    order = []
    playable = tuple(x[1] for x  in inspect.getmembers(CharacterCollection,inspect.isclass))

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
        
    def hitDetection(self,player,monster) :
        damage = player.attacking(monster.defense)
        if damage > 0 :
            monster.health -= damage
            return damage
        else :
            return 0

    def visualization(self,command:str,user:object):
        if user in self.team :
            if command == "Attack" or command == "attack" :
                for x in self.enemyTeam :
                    print(x.name)
                print("What is your target?",end=" ")
                target = self._getTarget(user,input())
                visDamage = self.hitDetection(user,target)
                if visDamage > 0 :
                    print(user.name+" hat "+target.name,visDamage,"Schaden zugefügt!")
                else :
                    print(user.name+" hat verfehlt!")
        else :
            print("Damn")

    def _getTarget(self,user,target_search) :
        if type(user) in self.playable :
            for i in self.enemyTeam :
                if i.name == target_search :
                    return i

    def getCmd(self) :
        for i in self.order :
            if i.state != "fnt":
                if type(i) in self.playable :
                    command = input("What do you intend to do? ")
                    self.visualization(command,i)
                else :
                    pass
            else :
                continue
    
    def __init__(self,figures:list) :
        for i in figures :
            if type(i) in self.playable :
                self.team.append(i)
            else :
                self.enemyTeam.append(i)

        for i in self.enemyTeam :
            rename=[]
            for z in self.enemyTeam:
                if i != z :
                    if i.name == z.name :
                        rename.append(z)
            if len(rename) > 0:
                rename.insert(0,i)
                for x in range(1,len(rename)+1) :
                        rename[x-1].name += f" {x}"

        self.speedOrder()
    
run = fightSystem([CharacterCollection.Healer("Sir Fed",[0,0,0,1,0],1),CharacterCollection.Knight("Sir Fred",[0,0,0,2,0],1),MonsterCollection.Goblin(10),MonsterCollection.BlueSlime(14),MonsterCollection.Goblin(8)])
run.getCmd()
