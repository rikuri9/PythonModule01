class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self.grow_rate = 0.8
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
            print(f"Height updated: {self._height:.0f}cm")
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

    def grow(self) -> None:
        self._height += self.grow_rate

    def age(self) -> None:
        self._age_days += 1


def ft_garden_security():
    rose = Plant("Rose", 15.0, 10)

    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25.0)
    rose.set_age(30)
    print()

    rose.set_height(-42)
    rose.set_age(-42)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
