from models.person import Person

class Staff(Person):
    def __init__(self, name, person_id, salary, department):
        super().__init__(name, person_id)
        self.salary = salary
        self.department = department

    def get_role(self):
        return "Staff"
