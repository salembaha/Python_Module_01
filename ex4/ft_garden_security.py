class SecurePlant:
    def __init__(self, name: str, height_cm: int, age_days: int) -> None:
        self.name = name
        self._height_cm = 0
        self._age_days = 0
        self._set_height(height_cm)
        self._set_age(age_days)

    def _set_height(self, height_cm: int) -> None:
        if height_cm >= 0:
            self._height_cm = height_cm

    def _set_age(self, age_days: int) -> None:
        if age_days >= 0:
            self._age_days = age_days

    def set_height(self, height_cm: int) -> None:
        if height_cm < 0:
            print(
                f"Invalid operation attempted: height {height_cm}cm "
                "[REJECTED]"
            )
            print("Security: Negative height rejected")
            return
        self._set_height(height_cm)
        print(f"Height updated: {self._height_cm}cm [OK]")

    def set_age(self, age_days: int) -> None:
        if age_days < 0:
            print(
                f"Invalid operation attempted: age {age_days} days "
                "[REJECTED]"
            )
            print("Security: Negative age rejected")
            return
        self._set_age(age_days)
        print(f"Age updated: {self._age_days} days [OK]")

    def get_height(self) -> int:
        return self._height_cm

    def get_age(self) -> int:
        return self._age_days

    def get_info(self) -> str:
        return f"{self.name} ({self.get_height()}cm, {self.get_age()} days)"


def main() -> None:
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose", 25, 30)
    print("Plant created: Rose")
    plant.set_height(25)
    plant.set_age(30)
    plant.set_height(-5)
    print(f"Current plant: {plant.get_info()}")


if __name__ == "__main__":
    main()
