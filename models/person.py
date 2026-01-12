from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, person_id):
        self.name = name
        self.id = person_id

    @abstractmethod
    def get_role(self):
        pass
