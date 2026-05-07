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
