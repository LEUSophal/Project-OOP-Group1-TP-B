from models.staff import Staff

class Nurse(Staff):
    def get_role(self):
        return "Nurse"

    def administer_medication(self):
        return f"Nurse {self.name} is administering medication."
