class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = round(height, 1)
        self.age_days = age
        self.total_growth = 0

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age_days} days old")

    def grow(self):
        self.height += 0.8
        self.total_growth += 0.8

    def age(self):
        self.age_days += 1


def ft_plant_growth():
    plant = Plant("Rose", 25.0, 30)
    week = range(1, 8)

    print("=== Garden Plant Growth ===")
    plant.show()
    for day in week:
        plant.grow()
        plant.age()
        print(f"=== Day {day} ===")
        plant.show()
    print(f"Growth this week: {plant.total_growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
