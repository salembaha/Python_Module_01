class Plant:
    def __init__(self, name: str, height_cm: int, age_days: int) -> None:
        self.name = name
        self.height_cm = height_cm
        self.age_days = age_days

    def display(self) -> None:
        print(f"{self.name}: {self.height_cm}cm, {self.age_days} days old")


def main() -> None:
    plants = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
        Plant("Planty McPlantface", 100, 18250),
    ]

    print("=== Garden Plant Registry ===")
    for index in range(len(plants)):
        plants[index].display()


if __name__ == "__main__":
    main()
