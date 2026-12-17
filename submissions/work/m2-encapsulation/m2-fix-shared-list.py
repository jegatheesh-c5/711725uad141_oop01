class Team:
    

    def __init__(self, name):
        self.members = []
        self.name = name

    def add(self, person):
        
        self.members.append(person)


red = Team("Red")
blue = Team("Blue")
red.add("Asha")
blue.add("Ravi")
print(red.members)
print(blue.members)
