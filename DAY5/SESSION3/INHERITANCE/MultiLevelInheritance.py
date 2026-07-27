class GrandFather:
    def skill(self):
        print("Reading Current Affairs")

class Father(GrandFather):
    def FatherSkill(self):
        print("Makes Money")

class Son(Father):
    def SonSkill(self):
        print("1.Watching Reels\n2.Sleeping\n3.Studying\n4.Eating")

# Instancce Of Son
son=Son()
son.SonSkill()
son.skill()
son.FatherSkill()