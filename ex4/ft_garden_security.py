class Plant:
    def __init__(self, name: str, height: float, age: int):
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
        print(f"{self.name}: {self.get_height():.1f}cm, {self.get_age()} days old")

    def grow(self):
        self._height += 0.8
        self.total_growth += 0.8

    def age(self):
        self._age += 1


def ft_garden_security():
    plant = Plant("Rose", 15.0, 10)

    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant.show()
    print()
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-42)
    plant.set_age(-42)
    print()
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    ft_garden_security()
