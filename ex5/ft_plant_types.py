class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self._height = round(height, 1)
        self._age = age
        self.total_growth = 0

    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be nagative")
            print("Height update rejected")
        else:
            self._height = round(height, 1)
            print(f"Height updated: {self._height}cm")

    def get_height(self):
        return self._height

    def set_age(self, age):
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def get_age(self):
        return self._age

    def show(self):
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self):
        self._height += 2.1
        self.total_growth += 2.1

    def age(self):
        self._age += 1


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = 0

    def bloom(self):
        if self.bloomed == 1:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")
            self.bloomed = 1

    def show(self):
        super().show()
        print(f" Color: {self.color}")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide")

    def show(self):
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self):
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow_and_age(self):
        self.grow()
        self.age()
        self.nutritional_value += 1


def ft_plant_types():
    flower = Flower("Rose", 15.0, 10, "red")
    tree = Tree("Oak", 200.0, 365, 5.0)
    vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)

    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    flower.bloom()
    print("[asking the rose to bloom]")
    flower.show()
    flower.bloom()
    print()

    print("=== Tree")
    tree.show()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print()

    print("=== Vegetable")
    vegetable.show()
    print("[make tomato grow and age for 20 days]")
    for day in range(20):
        vegetable.grow_and_age()
    vegetable.show()


if __name__ == "__main__":
    ft_plant_types()
