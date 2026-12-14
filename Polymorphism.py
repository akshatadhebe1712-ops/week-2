class Dog:

    def sound(self):
        print("Dog makes a barking sound")


class Cat:

    def sound(self):
        print("Cat makes a meowing sound")


class Cow:

    def sound(self):
        print("Cow makes a moo sound")


# Creating objects
dog1 = Dog()
cat1 = Cat()
cow1 = Cow()

# Calling the same method for different objects
dog1.sound()
cat1.sound()
cow1.sound()
