import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

class Octagon:
    def __init__(self, side):
        self.side = side
        self.sqrt2 = math.sqrt(2)
        self.k = 1 + self.sqrt2
    
    def circumscribed_radius(self):
        """Радиус описанной окружности"""
        return (self.side / 2) * math.sqrt(4 + 2 * self.sqrt2)
    
    def inscribed_radius(self):
        """Радиус вписанной окружности"""
        return (self.side / 2) * self.k
    
    def circumscribed_area(self):
        """Площадь описанной окружности"""
        r = self.circumscribed_radius()
        return math.pi * r * r
    
    def inscribed_area(self):
        """Площадь вписанной окружности"""
        r = self.inscribed_radius()
        return math.pi * r * r
    
    def perimeter(self):
        """Периметр восьмиугольника"""
        return 8 * self.side
    
    def area(self):
        """Площадь восьмиугольника"""
        return 2 * self.k * self.side * self.side
    
    def get_coordinates(self):
        """Координаты вершин восьмиугольника"""
        radius = self.circumscribed_radius()
        coords = []
        
        for i in range(8):
            angle = math.pi / 4 * i
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            coords.append((x, y))
        
        return coords
    
    def create_octagon_shape(self):
        """Создает фигуру восьмиугольника"""
        coords = self.get_coordinates()
        return Polygon(coords, edgecolor='blue', facecolor='lightblue', alpha=0.7)
    
    def create_circumscribed_circle(self):
        """Создает описанную окружность"""
        return Circle((0, 0), self.circumscribed_radius(), 
                     edgecolor='red', facecolor='none', linestyle='--')
    
    def create_inscribed_circle(self):
        """Создает вписанную окружность"""
        return Circle((0, 0), self.inscribed_radius(), 
                     edgecolor='green', facecolor='none', linestyle=':')
    
    def show_info(self):
        """ Информация о восьмиугольнике"""
        print("")
        print("         СВОЙСТВА ВОСЬМИУГОЛЬНИКА     ")
        print("")
        print(f" Длина стороны: {self.side:19.2f} ")
        print(f" Периметр: {self.perimeter():24.2f} ")
        print(f" Площадь: {self.area():26.2f} ")
        print(f" Радиус описанной окружности: {self.circumscribed_radius():8.2f} ")
        print(f" Радиус вписанной окружности: {self.inscribed_radius():10.2f} ")
        print(f" Площадь описанной окружности: {self.circumscribed_area():8.2f} ")
        print(f" Площадь вписанной окружности: {self.inscribed_area():10.2f} ")
        print("")
    
    def draw(self):
        """Рисует восьмиугольник с окружностями"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Добавляем фигуры
        ax.add_patch(self.create_circumscribed_circle())
        ax.add_patch(self.create_inscribed_circle())
        ax.add_patch(self.create_octagon_shape())
        
        # Настраиваем отображение
        limit = self.circumscribed_radius() * 1.2
        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        
        # Добавляем заголовок
        plt.title(f'Восьмиугольник со стороной {self.side}', fontsize=14)
        
        plt.tight_layout()
        plt.show()
    
    def get_all_properties(self):
        """Возвращает все свойства в виде словаря"""
        return {
            'side': self.side,
            'perimeter': self.perimeter(),
            'area': self.area(),
            'circumscribed_radius': self.circumscribed_radius(),
            'inscribed_radius': self.inscribed_radius(),
            'circumscribed_area': self.circumscribed_area(),
            'inscribed_area': self.inscribed_area()
        }