import math

# ПОЛИМОРФИЗМ (Polymorphism)

# --- ЗАДАНИЕ 1 и 2 ---

class Figure:
    def area(self):
        return 0
    
    def __int__(self):
        return int(self.area()) 
    
    def __str__(self):
        return "Неизвестная фигура"

class Rectangle(Figure):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def __str__(self):
        return f"Прямоугольник {self.width}x{self.height}"

class Circle(Figure):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * (self.radius ** 2)
    
    def __str__(self):
        return f"Круг (R={self.radius})"

class RightTriangle(Figure): 
    def __init__(self, a, b):
        self.a = a
        self.b = b
        
    def area(self):
        return 0.5 * self.a * self.b
    
    def __str__(self):
        return f"Треугольник (катеты {self.a}, {self.b})"

class Trapezoid(Figure):
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h
        
    def area(self):
        return 0.5 * (self.a + self.b) * self.h
    
    def __str__(self):
        return f"Трапеция (основания {self.a}, {self.b}, высота {self.h})"


# --- ЗАДАНИЕ 3 ---

class Shape:
    def __init__(self, x, y):
        self.x = x 
        self.y = y

    def show(self):
        print("Отображаю фигуру...")

    def save(self):
        print(f"Сохраняю фигуру {self.__class__.__name__} в файл...")

    def load(self):
        print("Загружаю фигуру...")

class SquareShape(Shape):
    def __init__(self, x, y, side):
        super().__init__(x, y)
        self.side = side
    
    def show(self):
        print(f"Рисуем КВАДРАТ в точке ({self.x},{self.y}) со стороной {self.side}")

class RectShape(Shape):
    def __init__(self, x, y, w, h):
        super().__init__(x, y)
        self.w, self.h = w, h
        
    def show(self):
        print(f"Рисуем ПРЯМОУГОЛЬНИК в ({self.x},{self.y}) размером {self.w}x{self.h}")

class CircleShape(Shape):
    def __init__(self, x, y, r):
        super().__init__(x, y)
        self.r = r
        
    def show(self):
        print(f"Рисуем КРУГ в ({self.x},{self.y}) радиусом {self.r}")


# === ПРОВЕРКА ===
if __name__ == "__main__":
    print("\n--- Задания 1 и 2 (Площади) ---")
    figures = [
        Rectangle(10, 5),
        Circle(4),
        RightTriangle(3, 4),
        Trapezoid(2, 4, 3)
    ]

    for fig in figures:
        print(f"{fig}: Площадь (int) = {int(fig)}")

    print("\n--- Задание 3 (Рисование) ---")
    sq = SquareShape(10, 10, 50)
    sq.show()
    sq.save()
    
    cr = CircleShape(5, 5, 20)
    cr.show()