class Plant:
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

    def grow(self, days: int = 1) -> None:
        self._height += self.grow_rate * days

    def age(self, days: int = 1) -> None:
        self._age_days += days


class Flower(Plant):
    def __init__(self, name: str, height: float, age_days: int, color: str) -> None:
        super().__init__(name, height, age_days)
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
        self, name: str,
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


def ft_plant_types() -> None:
    flower = Flower("Rose", 15.0, 10, "red")
    tree = Tree("Oak", 200.0, 365, 5.0)
    vegetable = Vegetable("Tomato", 5.0, 10, "April", 2.1)

    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    print("[asking the rose to bloom]")
    flower.bloom()
    flower.show()
    print()

    print("=== Tree")
    tree.show()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print()

    print("=== Vegetable")
    vegetable.show()
    print("[make tomato grow and age for 20 days]")
    vegetable.grow(20)
    vegetable.age(20)
    vegetable.show()


if __name__ == "__main__":
    ft_plant_types()
