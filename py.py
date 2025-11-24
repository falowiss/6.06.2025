
# 1. Атрибуты классов и статические методы
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1

class MathUtils:
    @staticmethod
    def add(a, b): return a + b
    @staticmethod
    def multiply(a, b): return a * b
    @staticmethod
    def factorial(n): return 1 if n <= 1 else n * MathUtils.factorial(n-1)

class User:
    total_users = 0
    def __init__(self):
        User.total_users += 1

# 2. Класс object
class EmptyClass:
    def __str__(self): return "This is an empty class"

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __eq__(self, other): return self.x == other.x and self.y == other.y

# 3. Строковое представление объекта
class Book:
    def __init__(self, title, author, year):
        self.title, self.author, self.year = title, author, year
    def __str__(self): return f"'{self.title}' by {self.author}"
    def __repr__(self): return f"Book('{self.title}', '{self.author}', {self.year})"

class Student:
    def __init__(self, name, grades):
        self.name, self.grades = name, grades
    def __str__(self):
        avg = sum(self.grades)/len(self.grades) if self.grades else 0
        return f"{self.name}, avg: {avg:.1f}"

# 4. Перегрузка операторов
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other): return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other): return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, other): return self.x * other.x + self.y * other.y

class Fraction:
    def __init__(self, num, den):
        self.num, self.den = num, den
    def __add__(self, other):
        return Fraction(self.num*other.den + other.num*self.den, self.den*other.den)
    def __sub__(self, other):
        return Fraction(self.num*other.den - other.num*self.den, self.den*other.den)
    def __mul__(self, other): return Fraction(self.num*other.num, self.den*other.den)
    def __truediv__(self, other): return Fraction(self.num*other.den, self.den*other.num)

class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
    def __eq__(self, other): return self.area() == other.area()

# 5. Абстрактные классы и методы
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): pass
    @abstractmethod
    def perimeter(self): pass

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14 * self.r ** 2
    def perimeter(self): return 2 * 3.14 * self.r

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2
    def perimeter(self): return 4 * self.s

class Animal(ABC):
    @abstractmethod
    def make_sound(self): pass

class Dog(Animal):
    def make_sound(self): return "Woof!"

class Cat(Animal):
    def make_sound(self): return "Meow!"

class DatabaseConnector(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def disconnect(self): pass

class PostgresConnector(DatabaseConnector):
    def connect(self): return "Connected to PostgreSQL"
    def disconnect(self): return "Disconnected from PostgreSQL"