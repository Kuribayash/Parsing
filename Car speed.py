class Car:
    def __init__(self, brand  = 'Lamborgini', ):
        self.brand  = brand
        self.speed = 0

    def accelerate(self, amount):
        self.speed += amount
        print(f"{self.brand} прискорюється на {amount} км/год.")

    def brake(self, amount):
        self.speed -= amount
        if self.speed < 0:
            self.speed = 0
        print(f"{self.brand} гальмує на {amount} км/год.")

    def show_speed(self):
        print(f"Поточна швидкість {self.brand}: {self.speed} км/год.")
car = Car()
car.accelerate(122)
car.brake(111)
car.show_speed()

