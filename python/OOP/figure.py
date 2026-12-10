# Тип доступа   Как пишется	            Что означает
# Public	    name	                Доступно всем	
# Protected	    _name	                Не трогай, это внутреннее
# Private	    __name	                Жестко скрыто
# __val - это ограничение языка (по имени не обратишься)
# _val - это не ограничение, это договоренность
# В данном проекте будут: инкапсуляция, наследование, полиморфизм

# Инкапсуляция — это объединение данных и методов, которые работают
# с данными, в один объект, а также скрытие внутренней реализации от внешнего мира.
# у нас это сеттеры/геттеры

# Наследование: Square наследует Rectangle и не пишет area() и perimeter() заново. 
# Он просто вызывает super().__init__(a, a)


# Полиморфизм (Единый интерфейс)
# В классе картин ты просто вызываешь area(). Python сам решает, какой метод использовать. Это полиморфизм.

from abc import ABC, abstractmethod

class figure(ABC) : 
    # Глобально АВС нужно для того, чтобы с помощью @abstractmethod избавиться 
    # от возможности потерять функции area/perimeter в классах, которые по своей сути figure

    # @ - декоратор
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Round(figure) :
    # __init__ - конструктор.
    def __init__(self, r) :
        self.rad = r

    def area(self):
        return round(3.14 * self.rad ** 2, 1)

    def perimeter(self):
        return round(2 * 3.14 * self.rad, 1)

    @property
    def rad(self):    # ГЕТТЕР (без аргументов, кроме self)
        return self._rad

    @rad.setter 
    def rad(self, r): # СЕТТЕР (принимает значение), вот здесь устанавливается связь!
        if r < 0:
            raise ValueError("Радиус не может быть отрицательным")
        self._rad = r

     # __str__ - строковый метод представления объекта, два подчеркивания по бокам означают перегрузку (аналог operator<< в С++)
    def __str__(self) :
        return f"round{self.rad}"

class Rectangle(figure):
    def __init__(self, a, b): # a - длина, b - ширина
        self.lenght = a
        self.width = b

    def area(self):
        return self.lenght * self.width

    def perimeter(self):
        return 2 * (self.lenght + self.width)

    @property
    def lenght(self):
        return self._lenght

    @lenght.setter
    def lenght(self, l):
        if l < 0:
            raise ValueError("Длина не может быть отрицательной")
        self._lenght = l

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, w):
        if w < 0:
            raise ValueError("Ширина не может быть отрицательной")
        self._width = w

    def __str__(self) :
        return f"rectangle{self.lenght, self.width}"

class Square(Rectangle):
    def __init__(self, a):
        super().__init__(a, a)

    # def area(self):
    #     return super().area() 

    # def perimeter(self):
    #     return super().perimeter()

    def __str__(self):
        return f"square{self.lenght, self.width}"

class Picture(): # - Это композиция, класс картина содержит класс фигур, но он не наследник класса
    def __init__(self):
        self.pic = []

    def append(self, f : figure) :
        self.pic.append(f)

    def area(self) :
        res = 0
        for shape in self.pic:
            res += shape.area()
        return res

    def __str__(self) :
        res = ""
        for shape in self.pic:
            res += str(shape) + ", "  
        return res

# - area и perimeter работают и так, прописывать повторно не надо, магия наследования. 
# Но __str__ переопределили явно, иначе выведет Rectangle

p, f1, f2 = Picture(), Square(3), Rectangle(5, 10)
p.append(f1)
p.append(f2)
print(p, p.area())