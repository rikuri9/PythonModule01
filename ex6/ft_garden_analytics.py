class Plant:
    class _Stats:
        def __init__(self):
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def add_grow(self):
            self._grow_count += 1

        def add_age(self):
            self._age_count += 1

        def add_show(self):
            self._show_count += 1

        def display(self):
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, {self._show_count} show")

    def __init__(self, name, height, age):
        self.name = name
        self._height = round(height, 1)
        self._age = age
        self.total_growth = 0
        self._stats = Plant._Stats()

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
        self._stats.add_show()

    def grow(self):
        self._height += 8
        self.total_growth += 8
        self._stats.add_grow()

    def age(self):
        self._age += 1
        self._stats.add_age()

    @staticmethod
    def is_year(days):
        return days >= 365

    @classmethod
    def anonymous():
        self.name = "Unknown plant"
        self._height = 0.0
        self._age = 0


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
        self.shade_count = 0

    def produce_shade(self):
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide")
        self.shade_count += 1

    def show(self):
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self._seeds = 0

    def bloom(self):
        super().bloom()
        self._seeds += 42
    

def ft_garden_analytics():
    flower = Flower("Rose", 15.0, 10, "red")
    tree = Tree("Oak", 200.0, 365, 5.0)
    seed = Seed("Sunflower", 80.0, 45, "yellow")

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print("Is 30 days more than a year? -> ", end="")
    print(Plant.is_year(30))
    print("Is 400 days more than a year? -> ", end="")
    print(Plant.is_year(400))
    print()

    print("=== Flower")
    flower.show()
    flower.bloom()
    print("[statistics for Rose]")
    flower._stats.display()
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.show()
    flower.bloom()
    print("[statistics for Rose]")
    flower._stats.display()
    print()

    print("=== Tree")
    tree.show()
    print("[statistics for Oak]")
    tree._stats.display()
    print(f" {tree.shade_count} shade")
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print("[statistics for Oak]")
    tree._stats.display()
    print(f" {tree.shade_count} shade")
    print()

    print("=== Seed")
    seed.show()
    seed.bloom()
    print(f" Seeds: {seed}")
    print("[make sunflower grow, age and bloom]")
    seed.show()
    seed.bloom()
    print("[statistics for Sunflower]")
    seed._stats.display()
    print()

    print("=== Anonymous")


if __name__ == "__main__":
    ft_garden_analytics()
