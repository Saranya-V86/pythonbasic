class Car:
    #Class attribute (shared by all cars)
    wheels=4

#Constructor(used to create object)
    def __init__(self,brand,model):
        self.brand=brand   #instance attribute
        self.model=model   #instance attribute

#Method(action)

    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels.")

obj1=Car("Maruthi","Swift")
obj1.display_info()