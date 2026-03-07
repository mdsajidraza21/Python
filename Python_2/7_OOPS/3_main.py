#Inheritance

# class Factorymumbai: #Parent class
#     a = "I am an attribute of mentioned inside Factory"
#     def hello(self):
#         print("hello I am a method mentioned inside Factory")

# class Factorypune(Factorymumbai): #Child class
#     pass

# obj = Factorymumbai()

# obj2 = Factorypune()

# print(obj.hello())


# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def show(self):
#         print(f"hello your name is {self.name}, {self.age}")


# class Human(Animal):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age = age

# animal1 = Animal("lion")
# person1 = Human("akarsh",23)

# person1.show()

# Multiple Inheritance

# class Animal:
#     name1 = "lion"

# class Human:
#     name2 = "harsh"

# class Robots(Animal,Human):
#     name3 = "charli123"

# obj = Robots()

# print(obj.name1) # from class Animal
# print(obj.name2) # from class Human
# print(obj.name3) # from class Robots

#MULTILEVEL INHERITANCE
class Factory:
    def __init__(self,material,zips):
        self.material = material
        self.zips = zips

class BhopalFactory(Factory):
    def __init__(self,material,zips,color):
        super()._init__(material,zips)
        self.color = color

class PuneFactory(BhopalFactory):
    def __init__(self,material,zips,color):
        super().__init__(self,material,zips,color)
        self.pockets = pockets


obj = PuneFactory("cotton",12,"red",4)