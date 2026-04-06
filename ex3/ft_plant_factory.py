class Plant:
    def __init__(self, name: str, height_cm: int, age_days: int) -> None:
        self.name = name
        self.height_cm = height_cm
        self.age_days = age_days

    def get_info(self) -> str:
        return f"{self.name} ({self.height_cm}cm, {self.age_days} days)"


def create_plant(name: str, height_cm: int, age_days: int) -> Plant:
    return Plant(name, height_cm, age_days)


def main() -> None:
    plant_data = (
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120),
    )
    plants = (
        create_plant(*plant_data[0]),
        create_plant(*plant_data[1]),
        create_plant(*plant_data[2]),
        create_plant(*plant_data[3]),
        create_plant(*plant_data[4]),
    )
    plant_count = 5

    print("=== Plant Factory Output ===")
    for index in range(plant_count):
        print(f"Created: {plants[index].get_info()}")
    print(f"Total plants created: {plant_count}")


if __name__ == "__main__":
    main()
