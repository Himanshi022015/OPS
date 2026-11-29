class Parrot:
    category = "bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
blu = Parrot ("blu" , 6)
woo = Parrot ("woo" , 9)
print("blu is a {}".format(blu.category))
print("woo is a {}".format(woo.category))
print("{} is a {}".format(blu.name,blu.age))
print("{} is a {}".format(woo.name,woo.age))


