# class Factory:
#     a = 12 # attribute of class
#     def hello(self): # method of class
#         print("How are you")

#     print("hello how are you i am getting initialized")

# #print(Factory().a)

# #Factory().hello()

# obj = Factory()

# print(obj.a)

# obj.hello()

# class Factory(material):
#     a = 12 # attribute of class

#     def hello(self): # method of class
#         print("how are you")



# obj = Factory()

# obj2 = Factory()

class Factory:
    def __init__(self,material,zips,pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets

    def show(self):
        print(f"your object details are {self.material}, {self.pockets}, {self.zips}")

        
reebok = Factory("leather",3,2)

campus = Factory("nylon",3,3)

#print(reebok.pockets)

reebok.show()