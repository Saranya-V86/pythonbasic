
###Method overriding
# class Cat:
#     def speak(self):
#         print("Meow")
# class Dog(Cat):
#     def speak(self):
#         print("Woof")
# s=Dog()
# s.speak()
### Method overloading
class Cat:
    def speak(self):
        print("Meow")
class Dog(Cat):
    def speak(self):
        print("Woof")
s=[Cat(),Dog()]
for i in s:
    i.speak()
