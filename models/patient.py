from models.person import Person

class Patient(Person):
    def __init__(self, name, person_id, diagnosis):
        super().__init__(name, person_id)
        self._diagnosis = diagnosis

    @property
    def diagnosis(self):
        return self._diagnosis

    @diagnosis.setter
    def diagnosis(self, value):
        if not value:
            raise ValueError("Diagnosis cannot be empty")
        self._diagnosis = value

    def get_role(self):
        return "Patient"
