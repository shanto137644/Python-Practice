
class Animal:
    def make_sound(self):
        print("Animals make different sounds")


class Dog(Animal):
    def make_sound(self):
        print("Dog says: Woof Woof!")


class Cat(Animal):
    def make_sound(self):
        print("Cat says: Meow Meow!")


class Cow(Animal):
    def make_sound(self):
        print("Cow says: Moo Moo!")


# Creating objects
dog = Dog()
cat = Cat()
cow = Cow()

# Calling the same method
dog.make_sound()
cat.make_sound()
cow.make_sound()
