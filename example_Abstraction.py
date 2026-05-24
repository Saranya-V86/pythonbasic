from abc import ABC, abstractmethod


class Animal(ABC): #Abstarct class
    @abstractmethod
    def speak(self):
        pass #Must be defined in the child class
class Dog(Animal):
    def speak(self):
        print("Woof")

dog=Dog()
dog.speak()

