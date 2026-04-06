class Plant:
    def __init__(self, name: str, height_cm: int) -> None:
        self.name = name
        self.height_cm = height_cm

    def grow(self) -> int:
        self.height_cm += 1
        return self.height_cm

    def get_report(self) -> str:
        return f"{self.name}: {self.height_cm}cm"

    def get_category(self) -> str:
        return "regular"


class FloweringPlant(Plant):
    def __init__(self, name: str, height_cm: int, flower_color: str) -> None:
        super().__init__(name, height_cm)
        self.flower_color = flower_color
        self.is_blooming = True

    def get_report(self) -> str:
        bloom_state = "blooming" if self.is_blooming else "not blooming"
        return (
            f"{self.name}: {self.height_cm}cm, {self.flower_color} flowers "
            f"({bloom_state})"
        )

    def get_category(self) -> str:
        return "flowering"


class PrizeFlower(FloweringPlant):
    def __init__(
        self,
        name: str,
        height_cm: int,
        flower_color: str,
        prize_points: int,
    ) -> None:
        super().__init__(name, height_cm, flower_color)
        self.prize_points = prize_points

    def get_report(self) -> str:
        base_report = super().get_report()
        return f"{base_report}, Prize points: {self.prize_points}"

    def get_category(self) -> str:
        return "prize"


class GardenManager:
    class GardenStats:
        def __init__(self) -> None:
            self.plants_added = 0
            self.total_growth = 0
            self.regular_plants = 0
            self.flowering_plants = 0
            self.prize_flowers = 0

        def register_plant(self, plant_category: str) -> None:
            self.plants_added += 1
            if plant_category == "prize":
                self.prize_flowers += 1
            elif plant_category == "flowering":
                self.flowering_plants += 1
            else:
                self.regular_plants += 1

        def record_growth(self, growth_cm: int) -> None:
            self.total_growth += growth_cm

        def get_report(self) -> str:
            return (
                f"Plants added: {self.plants_added}, Total growth: "
                f"{self.total_growth}cm\n"
                f"Plant types: {self.regular_plants} regular, "
                f"{self.flowering_plants} flowering, "
                f"{self.prize_flowers} prize flowers"
            )

    def __init__(self, owner_name: str) -> None:
        self.owner_name = owner_name
        self.plants = [None, None, None]
        self.plant_count = 0
        self.stats = GardenManager.GardenStats()

    def add_plant(self, plant: Plant) -> None:
        self.plants[self.plant_count] = plant
        self.plant_count += 1
        self.stats.register_plant(plant.get_category())
        print(f"Added {plant.name} to {self.owner_name}'s garden")

    def help_all_plants_grow(self) -> None:
        print(f"{self.owner_name} is helping all plants grow...")
        for index in range(self.plant_count):
            plant = self.plants[index]
            plant.grow()
            self.stats.record_growth(1)
            print(f"{plant.name} grew 1cm")

    def get_report(self) -> None:
        print(f"=== {self.owner_name}'s Garden Report ===")
        print("Plants in garden:")
        for index in range(self.plant_count):
            print(f"- {self.plants[index].get_report()}")
        print(self.stats.get_report())

    @classmethod
    def create_garden_network(
        cls,
        garden_names: list[str],
    ) -> tuple["GardenManager", "GardenManager"]:
        return (cls(garden_names[0]), cls(garden_names[1]))

    @staticmethod
    def format_scores(alice_score: int, bob_score: int) -> str:
        return f"Garden scores - Alice: {alice_score}, Bob: {bob_score}"

    @staticmethod
    def validate_height(height_cm: int) -> bool:
        return height_cm >= 0

    @staticmethod
    def count_prize_score(plant: PrizeFlower) -> int:
        return plant.prize_points


def main() -> None:
    print("=== Garden Management System Demo ===")

    network = GardenManager.create_garden_network(("Alice", "Bob"))
    alice_garden = network[0]
    bob_garden = network[1]

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)
    alice_garden.help_all_plants_grow()
    alice_garden.get_report()

    bob_plant = PrizeFlower("Lily", 60, "white", 12)
    bob_garden.add_plant(bob_plant)

    alice_score = (
        alice_garden.plants[0].height_cm
        + alice_garden.plants[1].height_cm
        + alice_garden.plants[2].height_cm
        + alice_garden.stats.total_growth
        + alice_garden.stats.prize_flowers * 10
    )
    bob_score = (
        bob_garden.plants[0].height_cm
        + GardenManager.count_prize_score(bob_plant)
        + bob_garden.stats.prize_flowers
    )
    print(GardenManager.format_scores(alice_score, bob_score))
    print("Total gardens managed: 2")
    print(f"Height validation test: {GardenManager.validate_height(42)}")


if __name__ == "__main__":
    main()
