# НАСЛЕДОВАНИЕ (Inheritance)

# --- ЗАДАНИЕ 1 ---

class Device:
    def __init__(self, brand, power):
        self.brand = brand
        self.power = power

    def info(self):
        return f"Устройство: {self.brand}, Мощность: {self.power}Вт"

class CoffeeMachine(Device):
    def __init__(self, brand, power, water_tank_size):
        super().__init__(brand, power) 
        self.water_tank_size = water_tank_size

    def make_coffee(self):
        print(f"[{self.brand}] Готовлю кофе... Вжух!")

class Blender(Device):
    def __init__(self, brand, power, speed_levels):
        super().__init__(brand, power)
        self.speed_levels = speed_levels

    def blend(self):
        print(f"[{self.brand}] Перемалываю смузи на скорости {self.speed_levels}!")

class MeatGrinder(Device):
    def grind_meat(self):
        print(f"[{self.brand}] Делаю фарш. Осторожно с пальцами!")


# --- ЗАДАНИЕ 2 ---

class Ship:
    def __init__(self, name, length):
        self.name = name
        self.length = length

    def swim(self):
        print(f"Корабль {self.name} плывет по волнам.")

class Frigate(Ship):
    def hunt_pirates(self):
        print(f"Фрегат {self.name} преследует пиратов!")

class Destroyer(Ship): # Эсминец
    def launch_torpedo(self):
        print(f"Эсминец {self.name} запускает торпеду! Пшшш!")

class Cruiser(Ship): # Крейсер
    def fire_main_caliber(self):
        print(f"Крейсер {self.name} дает залп из главных орудий! БАБАХ!")


# --- ЗАДАНИЕ 3 ---

class Money:
    def __init__(self, whole=0, cents=0):
        self.whole = whole
        self.cents = cents
        self.normalize() 

    def normalize(self):
        if self.cents >= 100:
            self.whole += self.cents // 100
            self.cents = self.cents % 100

    def display(self):
        print(f"Сумма: {self.whole}.{self.cents:02d}")

    def set_amount(self, whole, cents):
        self.whole = whole
        self.cents = cents
        self.normalize()

class Product(Money):
    def __init__(self, name, whole, cents):
        super().__init__(whole, cents)
        self.name = name

    def reduce_price(self, whole_minus, cents_minus):
        total_cents = (self.whole * 100 + self.cents) - (whole_minus * 100 + cents_minus)
        if total_cents < 0:
            print("Ошибка: Цена не может быть отрицательной!")
        else:
            self.whole = total_cents // 100
            self.cents = total_cents % 100
            print(f"Цена на '{self.name}' снижена.")

    def info(self):
        return f"Товар: {self.name}, Цена: {self.whole}.{self.cents:02d}"


# === ПРОВЕРКА ===
if __name__ == "__main__":
    print("--- Устройства ---")
    cm = CoffeeMachine("DeLonghi", 1500, 2.0)
    print(cm.info())
    cm.make_coffee()

    print("\n--- Корабли ---")
    aurora = Cruiser("Аврора", 126)
    aurora.swim()
    aurora.fire_main_caliber()

    print("\n--- Деньги и Продукты ---")
    apple = Product("Яблоко", 20, 50) 
    print(apple.info())
    
    print("Снижаем цену на 5.60...")
    apple.reduce_price(5, 60)
    print(apple.info())