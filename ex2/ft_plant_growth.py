class Plant:
    def __init__(self, name: str, height_cm: int, age_days: int) -> None:
        self.name = name
        self.height_cm = height_cm
        self.age_days = age_days

    def grow(self) -> None:
        self.height_cm += 1

    def age(self) -> None:
        self.age_days += 1

    def get_info(self) -> str:
        return f"{self.name}: {self.height_cm}cm, {self.age_days} days old"


def main() -> None:
    plants = (
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
        Plant("Planty McPlantface", 100, 18250),
    )

    plant_count = 4

    print("=== Day 1 ===")
    for index in range(plant_count):
        print(plants[index].get_info())

    initial_heights = (
        plants[0].height_cm,
        plants[1].height_cm,
        plants[2].height_cm,
        plants[3].height_cm,
    )
    initial_ages = (
        plants[0].age_days,
        plants[1].age_days,
        plants[2].age_days,
        plants[3].age_days,
    )

    for _ in range(6):
        for index in range(plant_count):
            plants[index].grow()
            plants[index].age()

    print("=== Day 7 ===")
    for index in range(plant_count):
        print(plants[index].get_info())

    print()

    for index in range(plant_count):
        growth_cm = plants[index].height_cm - initial_heights[index]
        age_days = plants[index].age_days - initial_ages[index]
        print(
            f"Growth this week ({plants[index].name}): "
            f"+{growth_cm}cm, +{age_days} days"
        )


if __name__ == "__main__":
    main()
