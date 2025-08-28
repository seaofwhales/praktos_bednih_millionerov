import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

class Octagon:
    def __init__(self, side_length):
        """
        Инициализация восьмиугольника
        
        Args:
            side_length (float): длина стороны восьмиугольника
        """
        self.side = side_length
        self.coefficient = 1 + math.sqrt(2)  # Константа для вычислений
    
    def get_circumscribed_radius(self):
        """Вычисляет радиус описанной окружности"""
        return (self.side / 2) * math.sqrt(4 + 2 * math.sqrt(2))
    
    def get_inscribed_radius(self):
        """Вычисляет радиус вписанной окружности"""
        return (self.side / 2) * (1 + math.sqrt(2))
    
    def get_circumscribed_area(self):
        """Вычисляет площадь описанной окружности"""
        radius = self.get_circumscribed_radius()
        return math.pi * (radius ** 2)
    
    def get_inscribed_area(self):
        """Вычисляет площадь вписанной окружности"""
        radius = self.get_inscribed_radius()
        return math.pi * (radius ** 2)
    
    def get_perimeter(self):
        """Вычисляет периметр восьмиугольника"""
        return 8 * self.side
    
    def get_area(self):
        """Вычисляет площадь восьмиугольника"""
        return 2 * (1 + math.sqrt(2)) * (self.side ** 2)
    
    def calculate_vertices(self):
        """Вычисляет координаты вершин восьмиугольника"""
        radius = self.get_circumscribed_radius()
        vertices = []
        
        for i in range(8):
            angle = math.pi / 4 * i - math.pi / 8  # Смещение для правильной ориентации
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            vertices.append((x, y))
        
        return vertices
    
    def create_octagon_patch(self):
        """Создает полигон восьмиугольника для отрисовки"""
        vertices = self.calculate_vertices()
        return Polygon(vertices, edgecolor='blue', linewidth=2, 
                      facecolor='lightblue', alpha=0.7)
    
    def create_circumscribed_circle(self):
        """Создает описанную окружность для отрисовки"""
        return Circle((0, 0), self.get_circumscribed_radius(), 
                     edgecolor='red', linewidth=2, facecolor='none')
    
    def create_inscribed_circle(self):
        """Создает вписанную окружность для отрисовки"""
        return Circle((0, 0), self.get_inscribed_radius(), 
                     edgecolor='green', linewidth=2, facecolor='none')
    
    def display_info(self):
        """Выводит информацию о восьмиугольнике"""
        info = f"""
        ИНФОРМАЦИЯ О ВОСЬМИУГОЛЬНИКЕ:
        {'=' * 40}
        Длина стороны: {self.side:.2f}
        Периметр: {self.get_perimeter():.2f}
        Площадь: {self.get_area():.2f}
        Радиус описанной окружности: {self.get_circumscribed_radius():.2f}
        Радиус вписанной окружности: {self.get_inscribed_radius():.2f}
        Площадь описанной окружности: {self.get_circumscribed_area():.2f}
        Площадь вписанной окружности: {self.get_inscribed_area():.2f}
        {'=' * 40}
        """
        print(info)
    
    def draw(self):
        """Отрисовывает восьмиугольник с окружностями"""
        # Создаем фигуру
        fig, ax = plt.subplots(figsize=(10, 10))
        
        # Добавляем элементы
        ax.add_patch(self.create_circumscribed_circle())
        ax.add_patch(self.create_inscribed_circle())
        ax.add_patch(self.create_octagon_patch())
        
        # Настройки отображения
        limit = self.get_circumscribed_radius() * 1.2
        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.set_aspect('equal')
        ax.grid(True, linestyle='--', alpha=0.7)
        ax.set_title('Восьмиугольник с описанной и вписанной окружностями', 
                    fontsize=14, fontweight='bold')
        
        # Добавляем легенду
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color='blue', lw=2, label='Восьмиугольник'),
            Line2D([0], [0], color='red', lw=2, label='Описанная окружность'),
            Line2D([0], [0], color='green', lw=2, label='Вписанная окружность')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        plt.show()