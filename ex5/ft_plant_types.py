class Plant:
    def __init__(self, name: str, height_cm: int, age_days: int) -> None:
        self.name = name
        self.height_cm = height_cm
        self.age_days = age_days

    def get_basic_info(self) -> str:
        return (
            f"{self.name}: {self.height_cm}cm, "
            f"{self.age_days} days"
        )


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height_cm: int,
        age_days: int,
        color: str,
    ) -> None:
        super().__init__(name, height_cm, age_days)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")

    def get_info(self) -> str:
        return f"{self.get_basic_info()}, {self.color} color"


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height_cm: int,
        age_days: int,
        trunk_diameter: int,
    ) -> None:
        super().__init__(name, height_cm, age_days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"{self.name} provides 78 square meters of shade")

    def get_info(self) -> str:
        return f"{self.get_basic_info()}, {self.trunk_diameter}cm diameter"


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height_cm: int,
        age_days: int,
        harvest_season: str,
        nutritional_value: str,
    ) -> None:
        super().__init__(name, height_cm, age_days)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_info(self) -> str:
        return f"{self.get_basic_info()}, {self.harvest_season} harvest"

    def describe_nutrition(self) -> None:
        print(f"{self.name} is rich in {self.nutritional_value}")


def main() -> None:
    plants = (
        Flower("Rose", 25, 30, "red"),
        Flower("Tulip", 20, 18, "yellow"),
        Tree("Oak", 500, 1825, 50),
        Tree("Maple", 420, 1460, 35),
        Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Carrot", 35, 60, "autumn", "beta-carotene"),
    )
    plant_count = 6

    print("=== Garden Plant Types ===")
    for index in range(plant_count):
        print(plants[index].get_info())

    for index in range(2):
        plants[index].bloom()

    for index in range(2, 4):
        plants[index].produce_shade()

    for index in range(4, 6):
        plants[index].describe_nutrition()


if __name__ == "__main__":
    main()
