class Employee :
    def __init__(self, name  = 'Victor', position ='Bugalter', salary = 20014.13781267):
        self.name  = name
        self.position  = position
        self.salary  = salary

    def get_salary_info(self):
        print(self.name , self.position ,self.salary )
em = Employee ()
em.get_salary_info()
