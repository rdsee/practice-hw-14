# class Car:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def show_info(self):
#         print(f"Name: {self.name}")
#         print(f"Price: {self.price}")
#
#     def __add__(self, other):
#         if isinstance(other, Car): #Функция проверяет — является ли объект other экземпляром класса Car.
#             return self.price + other.price
#         elif other > 0:
#             return self.price + other
#         else:
#             raise ValueError("Incorrect param")
#
# toyota = Car("toyota", 100)
# toyota.show_info()
#
# bmw = Car("bmw", 200)
# bmw.show_info()
#
# result = toyota + bmw
# print(result)

# class Rational:
#     def __init__(self, a=0, b=1):
#         a = int(a)
#         b = int(b)
#         if b == 0:
#             raise ValueError("Illegal value of the denominator")
#         self.__numerator = a #числитель
#         self.__denominator = b #знаменатель
#         self.__reduce()
#         # Сокращение дроби.
#
#     def __reduce(self):
#         #функция для нахождения наибольшего общего делителя
#         def gcd(a, b):
#             if a == 0:
#                 return b
#             if b == 0:
#                 return a
#             elif a >= b:
#                 return gcd(a % b, b)
#             else:
#                 return gcd(a, b % a)
#         sign = 1
#         if (self.__denominator > 0 > self.__denominator) or \
#             (self.__numerator < 0 < self.__denominator):
#             sign = -1
#         a, b = abs(self.__numerator), abs(self.__denominator)
#         c = gcd(a, b)
#         self.__numerator = sign * (a // c)
#         self.__denominator = b // c
#
#     def __clone(self):
#         return Rational(self.__numerator, self.__denominator)
#
#     @property
#     def numerator(self):
#         return self.__numerator
#
#     @numerator.setter
#     def numerator(self, value):
#         self.__numerator = value
#         self.__reduce()
#
#     @property
#     def denominator(self):
#         return self.__denominator
#
#     @denominator.setter
#     def denominator(self, value):
#         value = int(value)
#         if value == 0:
#             raise ValueError("Illegal value of the denominator")
#         self.__denominator = value
#         self.__reduce()
#
#     #Привести дробь к строке
#     def __str__(self):
#         return f"{self.__numerator} / {self.__denominator}"
#
#     def __repr__(self):
#         return self.__str__()
#
#     #привести дробь к вещественному значению.
#     def __float__(self):
#         if self.__denominator == 0:
#             raise ZeroDivisionError
#         return self.__numerator / self.__denominator
#
#     #привести дробь к логическому значению.
#     def __bool__(self):
#         return self.__numerator != 0
#
#     #сложение обыкновенных дробей
#     # Сложение обыкновенных дробей.
#
#     def __iadd__(self, rhs):  # +=
#         if isinstance(rhs, Rational):
#             a = self.numerator * rhs.denominator + \
#                 self.denominator * rhs.numerator
#             b = self.denominator * rhs.denominator
#             self.__numerator, self.__denominator = a, b
#             self.__reduce()
#             return self
#         else:
#             raise ValueError("Illegal type of the argument")
#
#     # drob1 + drob2 ====> drob1 += drob2
#     def __add__(self, rhs):  # +
#         return self.__clone().__iadd__(rhs)
#
#     # Вычитание обыкновенных дробей.
#
#     def __isub__(self, rhs):  # -=
#         if isinstance(rhs, Rational):
#             a = self.numerator * rhs.denominator - \
#                 self.denominator * rhs.numerator
#             b = self.denominator * rhs.denominator
#             self.__numerator, self.__denominator = a, b
#             self.__reduce()
#             return self
#         else:
#             raise ValueError("Illegal type of the argument")
#
#     def __sub__(self, rhs):  # -
#         return self.__clone().__isub__(rhs)
#
#     # Умножение обыкновенных дробей.
#
#     def __imul__(self, rhs):  # *=
#         if isinstance(rhs, Rational):
#             a = self.numerator * rhs.numerator
#             b = self.denominator * rhs.denominator
#             self.__numerator, self.__denominator = a, b
#             self.__reduce()
#             return self
#         else:
#             raise ValueError("Illegal type of the argument")
#
#     def __mul__(self, rhs):  # *
#         return self.__clone().__imul__(rhs)
#
#     # Деление обыкновенных дробей.
#
#     def __itruediv__(self, rhs):  # /=
#         if isinstance(rhs, Rational):
#             a = self.numerator * rhs.denominator
#             b = self.denominator * rhs.numerator
#             if b == 0:
#                 raise ValueError("Illegal value of the denominator")
#             self.__numerator, self.__denominator = a, b
#             self.__reduce()
#             return self
#         else:
#             raise ValueError("Illegal type of the argument")
#
#         # Отношение обыкновенных дробей.
#
#     def __eq__(self, rhs):  # ==
#         if isinstance(rhs, Rational):
#             return (self.numerator == rhs.numerator) and \
#                 (self.denominator == rhs.denominator)
#         else:
#             return False
#
#     def __ne__(self, rhs):  # !=
#         if isinstance(rhs, Rational):
#             return not self.__eq__(rhs)
#         else:
#             return False
#
#     def __gt__(self, rhs):  # >
#         if isinstance(rhs, Rational):
#             return self.__float__() > rhs.__float__()
#         else:
#             return False
#
#     def __lt__(self, rhs):  #
#         if isinstance(rhs, Rational):
#             return self.__float__() < rhs.__float__()
#         else:
#             return False
#
#     def __ge__(self, rhs):  # >=
#         if isinstance(rhs, Rational):
#             return not self.__lt__(rhs)
#         else:
#             return False
#
#     def __le__(self, rhs):  # <=
#         if isinstance(rhs, Rational):
#             return not self.__gt__(rhs)
#         else:
#             return False

# class SmallMixin:
#     def size(self):
#         return f'{self.name} is small'
#
# class Car(SmallMixin):
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# class House(SmallMixin):
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address
#
# car = Car('ToyCar', 100)
# house = House('MyHouse', 'ул. Ленина 5')
#
# print(car.size())    # ToyCar is small
# print(house.size())  # MyHouse is small

# class Dog:
#     def speak(self):
#         return "Гав"
#
# class Cat:
#     def speak(self):
#         return "Мяу"
#
# class Duck:
#     def speak(self):
#         return "Кря"
#
# animals = [Dog(), Cat(), Duck()]
# for animal in animals:
#     print(animal.speak())  # у каждого своя реализация