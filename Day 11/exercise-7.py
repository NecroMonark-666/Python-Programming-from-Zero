# Polymorphism

# Create two classes:
# - Dog
# - Cat
# Both should have a method called sound().

# Dog should print Bark.

# Cat should print Meow.

# Create objects and call their methods.

class Dog:

    def sound(self):
        print ("Dog is Barking")

class Cat:

    def sound(self):
        print ("Cat is Meowing")


d = Dog()
c = Cat()

d.sound()
c.sound()
