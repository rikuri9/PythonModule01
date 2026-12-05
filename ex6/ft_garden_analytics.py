class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def add_grow(self) -> None:
            self._grow_count += 1

        def add_age(self) -> None:
            self._age_count += 1

        def add_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_count} grow,"
                  f"{self._age_count} age,"
                  f" {self._show_count} show")
  
    def __init__(
        self, name: str, height: float, age_days: int, grow_rate: float = 0.8
    ) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self.grow_rate = grow_rate
        if self._is_valid_height(height):
            self._height = height
        if self._is_valid_age(age_days):
            self._age_days = age_days
        self._stats = Plant._Stats()

    def _is_valid_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        return True

    def _is_valid_age(self, age_days: int) -> bool:
        if age_days < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        return True

    def set_height(self, height: float) -> None:
        if self._is_valid_height(height):
            self._height = height
            print(f"Height updated: {self._height:.1f}cm")
        else:
            print("Height update rejected")

    def set_age(self, age_days: int) -> None:
        if self._is_valid_age(age_days):
            self._age_days = age_days
            print(f"Age updated: {self._age_days} days")
        else:
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age_days} days old")
        self._stats.add_show()

    def grow(self, days: int = 1) -> None:
        self._height += self.grow_rate * days
        self._stats.add_grow()

    def age(self, days: int = 1) -> None:
        self._age_days += days
        self._stats.add_age()

    @staticmethod
    def is_older_than_year(age_days: int) -> bool:
        return age_days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        color: str,
        grow_rate: float = 0.8) -> None:
        super().__init__(name, height, age_days, grow_rate)
        self.color = color
        self.bloomed = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.bloomed is True:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age_days: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age_days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        harvest_season: str,
        grow_rate: float
    ) -> None:
        super().__init__(name, height, age_days, grow_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def grow(self, days: int = 1) -> None:
        super().grow(days)
        self.nutritional_value += days * 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += days * 0.5

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:.0f}")


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age_days: int, color: str
    ) -> None:
        super().__init__(name, height, age_days, color)
        self._seed = 0

    def bloom(self, seed: int = 42) -> None:
        super().bloom()
        self._seed = seed
    
    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed}")


def show_stats(self) -> None:
    self._stats.display()


def ft_garden_analytics():
    flower = Flower("Rose", 15.0, 10, "red", 8.0)
    tree = Tree("Oak", 200.0, 365, 5.0)
    seed = Seed("Sunflower", 80.0, 45, "yellow")

    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in [30, 400]:
        print(f"Is {days} days more than a year? -> {Plant.is_older_than_year(days)}")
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
    print(f" {tree.shade_count()} shade")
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
