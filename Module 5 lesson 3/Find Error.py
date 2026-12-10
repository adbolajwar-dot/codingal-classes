# PART 1: Create the parent class
class FamilyMember:
    def __init__(self, eye_color, height_cm):
        self.eye_color = eye_color
        self.height = height_cm

    def show_traits(self):
        print("Eye Color:", self.eye_color)
        print("Height (cm):", self.height_cm)


# PART 2: Create the child class
class Kid(FamilyMember):

    def __init__(self, name, age, eye_color, height_cm):
        self.name = name
        self.age = age
        super().__init__(eye_color, height_cm)

    # PART 3: Override the parent method
    def show_traits(self):
        print("Name:", self.name)
        print("Age:", self.age)
        super().show_traits()

    # PART 4: Add a new method
    def favorite_hobby(self, hobby):
        print(self.name, "loves", hobby)


# PART 5: Create an object
child = Kid("Maya", 10, "brown", 140)

# PART 6: Display the details
child.show_traits()
child.favorite_hobby("painting")

# PART 7: Check inheritance
print("Is Kid a subclass of FamilyMember?",
      issubclass(Kid, FamilyMember))

