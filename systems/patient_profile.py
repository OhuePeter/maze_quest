import random

class PatientProfile:

    def __init__(self):

        self.first_name = ""

    def set_name(self, name):

        self.first_name = name

    def success_message(self):

        return random.choice([
            f"Excellent work, {self.first_name}.",
            f"Great progress, {self.first_name}.",
            f"Outstanding effort, {self.first_name}.",
            f"Recovery happens one step at a time, {self.first_name}."
        ])

    def encouragement_message(self):

        return random.choice([
            f"Keep going, {self.first_name}.",
            f"Focus on smooth movement, {self.first_name}.",
            f"Stay steady and patient, {self.first_name}.",
            f"You're improving with each attempt, {self.first_name}."
        ])
