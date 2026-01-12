from models.staff import Staff

class Doctor(Staff):
    def get_role(self):
        return "Doctor"

    def perform_surgery(self):
        return f"Dr. {self.name} is performing surgery."
