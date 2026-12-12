class Item:
    def __init__(self, name: str, weight: float):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} ({self.weight} кг)"


class Weapon(Item):
    def __init__(self, name: str, weight: float, damage_bonus: int):
        super().__init__(name, weight)
        self.damage_bonus = damage_bonus


class Potion(Item):
    def __init__(self, name: str, weight: float, heal_amount: int):
        super().__init__(name, weight)
        self.heal_amount = heal_amount


class Inventory:
    def __init__(self, max_weight: float = 20.0):
        self.max_weight = max_weight
        self.items: list[Item] = []

    def current_weight(self) -> float:
        return sum(item.weight for item in self.items)

    def add_item(self, item: Item) -> bool:
        if self.current_weight() + item.weight <=  self.max_weight:
            self.items.append(item)
            print(f"[Інвентар] Додано: {item}")
            return True
        print(f"[Інвентар] Заважко! Не вдалося взяти {item.name}")
        return False

    def get_potions(self) -> list[Potion]:
       return [item for item in self.items if isinstance(item, Potion)]

    def remove_item(self, item: Item):
        if item in self.items:
            self.items.remove(item)