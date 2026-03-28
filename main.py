# # ### **Вопрос 1 – Классы и объекты**

# # **RU:** Объясните, что такое класс и объект в Python. Приведите пример.
# # **EN:** Explain what a class and an object are in Python. Give an example.
# # **TJ:** Шарҳ диҳед, ки класс ва объект дар Python чистанд. Мисол биёред.
# javab:
# agar ma dar nazar begirem ke class form ya yak porseshname ast object form ast ke itelahat ya javab hay an porseshname ast yani object yak namona az class ast ke ba an class mojodyat midahad yani object dara khasiyat hay hamchpn raftar v name v .... ast

# # ### **Вопрос 2 – Атрибуты и методы**

# # **RU:** Чем отличаются атрибуты класса и атрибуты экземпляра? Что такое методы и для чего они нужны?
# # **EN:** What is the difference between class attributes and instance attributes? What are methods and why are they used?
# # **TJ:** Атрибутҳои класс ва атрибутҳои объект чӣ фарқ доранд? Методҳо чистанд ва барои чӣ истифода мешаванд?

# javab:
# bray ijad kardan attribute objict az init estefada mishavad ama bray attribute class az init beron ijad mishavad atrubute hay class bedon object misha faryad kasr neki bray atrribute hay obejct bayad obejct sazem method function ha ast ke daron class ijad mishavad v bray khaiyet ya raftar bray an class estefada mishavad

# # ### **Вопрос 3 – Инкапсуляция**

# # **RU:** Что такое инкапсуляция в Python и как реализовать защищённые или приватные атрибуты?
# # **EN:** What is encapsulation in Python and how to implement protected or private attributes?
# # **TJ:** Инкапсуляция дар Python чист ва чӣ гуна атрибутҳои махфӣ ё ҳифзшударо эҷод кардан мумкин аст?

# javab:
# encapsulation ya capsula sazi dar python yak namod az barnama sazi oop ast ke bray penhan kardan object dakhel class estefada mishavad ke ma az ba asani dastok payda nakonem v ba tavaja ba taref khodesh dastok payda konem 3 namod encapsulation darem ke yak public atrribute ha hadi v protected ba yak(shift - minuse) _ ijadad mishavad v faqat dar class khod ya class ha child ke inhert kada gi ast dastok darad v digari private ast ke  ba do (shift - minuse) __ ijad mishavad ke faqat dar class khod dastok dara 

# # ### **Вопрос 4 – Наследование**

# # **RU:** Что такое наследование? Приведите пример, как создать дочерний класс от родительского.
# # **EN:** What is inheritance? Give an example of creating a child class from a parent class.
# # **TJ:** Наследгирӣ чист? Мисол биёред, ки чӣ гуна синфи фарзанд аз синфи падар эҷод мешавад.

# javab : 
# inhertance yak digar az namod ha barnama sazi oop ast ke mitavanad class hay ijad konad ke khasiyat v vizhagi hay yakkhela darad dar zandagi tori ke farzand ha khasiyat hay valedin ra be ars mibarad mosl chashm qad v ... dar python ham class child method hay class valadinn ra be ars mibarad

# # ### **Вопрос 5 – Полиморфизм**

# # **RU:** Объясните, что такое полиморфизм и приведите пример метода, который переопределяется в дочерних классах.
# # **EN:** Explain what polymorphism is and give an example of a method overridden in child classes.
# # **TJ:** Полиморфизм чист ва мисоли методеро диҳед, ки дар синфҳои фарзандӣ бознавсозӣ мешавад.

# javab :
# palamafizm yaki digar az namod hay barnama sazi oop ast ke method valadin ra  class child migira v baray overridden kardan supper pak mikonem v baznavisi mikonem 





# # ##TASKS



# # ## **Задача 1 – BankAccount / Счёт в банке / Ҳисоби бонкӣ**

# # **RU:** Создайте класс `BankAccount` с атрибутами `owner` (строка) и `balance` (по умолчанию 0).
# # Методы: `deposit(amount)` – пополнение, `withdraw(amount)` – снятие (если хватает средств, иначе `"Недостаточно средств"`), `__str__()` – вывод баланса.
# # **Задача:** Создать счёт `"Alice"` с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
# # *Объяснение:* Проверяет создание класса, методы и контроль баланса.

# # **EN:** Create a class `BankAccount` with attributes `owner` (string) and `balance` (default 0).
# # Methods: `deposit(amount)`, `withdraw(amount)` (check if enough balance, otherwise print `"Insufficient funds"`), `__str__()`.
# # **Task:** Create account `"Alice"` with 1000, deposit 500, withdraw 2000, print final balance.
# # *Explanation:* Tests class creation, methods, and balance control.

# # **TJ:** Синфи `BankAccount` бо хусусиятҳои `owner` (стринг) ва `balance` (бо арзиши 0) эҷод кунед.
# # Методҳо: `deposit(amount)`, `withdraw(amount)` (агар маблағ кофӣ бошад, набошад `"Недостаточно средств"`), `__str__()`.
# # **Вазифа:** Ҳисоби `"Alice"` бо 1000 эҷод кунед, 500 гузоред, 2000 бароред, натиҷаро чоп кунед.
# # *Шарҳ:* Маҳорати эҷоди класс, метод ва идоракунии маблағро месанҷад.


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance
    
#     def deposit(self, amount):
#         self.balance += amount
#         return f'balance is : {self.balance}'
    
#     def withdraw(self, amount):
#         if amount > self.balance:
#             return "Недостаточно средств"
#         else:
#             self.balance -= amount
        
#     def __str__(self):
#         return self.balance
    
# t = BankAccount("Alice", 1000)
# print(t.deposit(500))
# print(t.withdraw(2000))
# print(t.__str__())
















# # ## **Задача 2 – Student / Студент / Синф Student**

# # **RU:** Класс `Student` с атрибутами `name` и `score`.
# # Метод `is_passed()` возвращает True, если балл >= 60.
# # *Объяснение:* Проверка методов, условий и логики возврата True/False.

# # **EN:** Class `Student` with attributes `name` and `score`.
# # Method `is_passed()` returns True if score >= 60.
# # *Explanation:* Tests method logic and conditional return of True/False.

# # **TJ:** Синфи `Student` бо хусусиятҳои `name` ва `score`.
# # Метод `is_passed()` True бармегардонад, агар хол >= 60 бошад.
# # *Шарҳ:* Маҳорати метод ва шартҳои баргардонидани True/False-ро месанҷад.



# class Student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score
    
#     def is_passed(self):
#         if self.score >= 60:
#             return True
#         else:
#             return False

# t = Student("Ali", 100)
# print(t.is_passed())









# # ## **Задача 3 – User / Пользователь / Истифодабаранда**

# # **RU:** Атрибуты: `login`, защищённый `__password`.
# # Методы: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.

# # **EN:** Attributes: `login`, protected `__password`.
# # Methods: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Explanation:* Tests encapsulation and password handling methods.

# # **TJ:** Хусусиятҳо: `login`, махфӣ `__password`.
# # Методҳо: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Шарҳ:* Маҳорати инкапсуляция ва идоракунии паролро месанҷад.



# class User:
#     def __init__(self, login, password):
#         self.login = login
#         self.__password = password
#     def check_password(self, p):
#         return self.__password == p
    
#     def change_password(self, old, new):
#         if self.__password == old:
#             self.__password = new
#             return self.__password
#         else:
#             return "Error"

# t = User("1122", "12345")
# print(t.check_password("12345"))
# print(t.change_password("12345", "22222"))







# # ## **Задача 4 – Product / Товар / Маҳсулот**

# # **RU:** Атрибуты: `name`, `price`, `quantity`.
# # Метод `total_price()` → общая стоимость.
# # *Объяснение:* Проверка расчёта на основе атрибутов.

# # **EN:** Attributes: `name`, `price`, `quantity`.
# # Method `total_price()` → total cost.
# # *Explanation:* Tests calculation using attributes.

# # **TJ:** Хусусиятҳо: `name`, `price`, `quantity`.
# # Метод `total_price()` → арзиши умумӣ.
# # *Шарҳ:* Маҳорати ҳисобкунии умумӣ бо истифода аз атрибутҳоро месанҷад.



# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
    
#     def total_price(self):
#         return f'name: {self.name}, price: {self.price}, quantity: {self.quantity}'
    
# t = Product("banana", 10, 200)
# print(t.total_price())






# # ## **Задача 5 – Rectangle / Прямоугольник / Мукаммал**

# # **RU:** Атрибуты: `length`, `width`.
# # Методы: `area()` – площадь, `perimeter()` – периметр.
# # *Объяснение:* Проверка методов вычисления площади и периметра.

# # **EN:** Attributes: `length`, `width`.
# # Methods: `area()` – area, `perimeter()` – perimeter.
# # *Explanation:* Tests area and perimeter calculations.

# # **TJ:** Хусусиятҳо: `length`, `width`.
# # Методҳо: `area()` – масоҳат, `perimeter()` – периметр.
# # *Шарҳ:* Маҳорати ҳисоб кардани масоҳат ва периметрро месанҷад.

# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
    
#     def area(self):
#         return self.width * self.length

#     def perimeter(self):
#         return 2 * (self.width + self. length)
    
# t = Rectangle(10, 20)
# print(t.area())
# print(t.perimeter())





# # ## **Задача 6 – Car / Машина / Машина**

# # **RU:** Атрибуты: `brand`, `year`.
# # Метод `info()` → вывод данных.
# # *Объяснение:* Проверка атрибутов и метода для вывода информации.

# # **EN:** Attributes: `brand`, `year`.
# # Method `info()` → print data.
# # *Explanation:* Tests object attributes and information output method.

# # **TJ:** Хусусиятҳо: `brand`, `year`.
# # Метод `info()` → маълумотро чоп мекунад.
# # *Шарҳ:* Маҳорати атрибутҳо ва чоп кардани маълумотро месанҷад.


# class Car:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year
    
#     def info(self):
#         return f'brand : {self.brand}, car s year : {self.year}'

# t = Car("BMW", 10)
# print(t.info())
# print(t.brand)
# print(t.year)






# # ## **Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед**

# # **RU:** Классы: `Car`, `Bike`.
# # Метод `move()` → вывод того, как они двигаются.
# # *Объяснение:* Проверка полиморфизма и переопределения методов.

# # **EN:** Classes: `Car`, `Bike`.
# # Method `move()` → print how they move.
# # *Explanation:* Tests polymorphism and method overriding.

# # **TJ:** Синфҳо: `Car`, `Bike`.
# # Метод `move()` → намоиш медиҳад, ки чӣ гуна ҳаракат мекунанд.
# # *Шарҳ:* Маҳорати полиморфизм ва бознавсозии методҳоро месанҷад.


# class parrent:
#     def move(self):
#         pass

# class car(parrent):
#     def move(self):
#         return "i can move in ground"
    
# class Bike(parrent):
#     def move(self):
#         return "i can move in ground"

# tt = car()
# bb = Bike()
# print(tt.move())
# print(bb.move())





# # ## **Задача 8 – Shape / Фигура / Шакл**

# # **RU:** Класс `Shape`. Дочерние: `Rectangle`, `Circle`.
# # Метод `area()`.
# # *Объяснение:* Проверка наследования и вычисления площади для разных фигур.

# # **EN:** Class `Shape`. Children: `Rectangle`, `Circle`.
# # Method `area()`.
# # *Explanation:* Tests inheritance and area calculation for different shapes.

# # **TJ:** Синфи `Shape`. Фарзандон: `Rectangle`, `Circle`.
# # Метод `area()`.
# # *Шарҳ:* Маҳорати меросгирӣ ва ҳисобкунии масоҳатро месанҷад.

# import math
 
# class Shape:
#     def area(self):
#         pass


# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#     def area(self):
#         return self.length * self.width
    
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return math.pi * (self.radius ** 2)
    

# r = Rectangle(20, 30)
# c = Circle(3)

# print(r.area())
# print(c.area())







# # ## **Задача 9 – Transport / Транспорт / Нақлиёт**

# # **RU:** Класс `Transport`. Дочерние: `Plane`, `Train`.
# # Метод `speed()`.
# # *Объяснение:* Проверка наследования и реализации методов в дочерних классах.

# # **EN:** Class `Transport`. Children: `Plane`, `Train`.
# # Method `speed()`.
# # *Explanation:* Tests inheritance and child class method implementation.

# # **TJ:** Синфи `Transport`. Фарзандон: `Plane`, `Train`.
# # Метод `speed()`.
# # *Шарҳ:* Маҳорати меросгирӣ ва иҷрои методҳоро месанҷад.




# class Transport:
#     def speed(self):
#         pass

# class Plane(Transport):
#     def speed(self, km):
#         return f'plane : {km} dar soat szarezesh ast'

# class Train(Transport):
#     def speed(self, km):
#         return f'Train : {km} dar soat szarezesh ast'
    

# tt = Plane()
# bb = Train()

# print(tt.speed(200))
# print(bb.speed(250))


        




# # ## **Задача 10 – Book / Книга / Китоб**

# # **RU:** Атрибуты: `title`, `author`.
# # Создать объект и вывести данные.
# # *Объяснение:* Проверка создания объекта и доступа к атрибутам.

# # **EN:** Attributes: `title`, `author`.
# # Create an object and print data.
# # *Explanation:* Tests object creation and attribute access.

# # **TJ:** Хусусиятҳо: `title`, `author`.
# # Объект эҷод кунед ва маълумотро чоп кунед.
# # *Шарҳ:* Маҳорати эҷоди объект ва дастрасӣ ба атрибутҳоро месанҷад.



# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
    
#     def show_info(self):
#         return f'book s title is : {self.title}, nams s author is {self.author}'
    
# tt = Book("Namidanom", "Ali")
# print(tt.show_info())
# print(tt.author)
# print(tt.title)




