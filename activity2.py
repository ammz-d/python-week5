
class Animal:
    def move(self):
        print("This animal moves...")
class Dog(Animal):
    def move(self):
        print("The dog is running on the ground.")
class Bird(Animal):
    def move(self):
        print("The bird is flying in the sky.")
class Fish(Animal):
    def move(self):
        print("The fish is swimming in the water.")
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()  
