class Transport:
    def __init__(self, speed):
        self.speed = speed

    def move(self):
        print(f"Рухається зі швидкістю {self.speed} км/год")


class Car(Transport):
    def __init__(self, speed):
        super().__init__(speed)

    def move(self):
        print(f"Автомобіль їде зі швидкістю {self.speed} км/год")


class Bicycle(Transport):
    def __init__(self, speed):
        super().__init__(speed)

    def move(self):
        print(f"Велосипед рухається зі швидкістю {self.speed} км/год")



car = Car(90)
bike = Bicycle(20)

car.move()
bike.move()