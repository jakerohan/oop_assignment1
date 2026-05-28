class Member:
    def __init__(self, member_id, name, gender, age, ph_number):
        self.member_id = member_id
        self.name = name
        self.gender = gender
        self.age = age
        self.ph_number = ph_number
        self.sessions = []

    def __str__(self):
        return f'Name: {self.name} - ID: {self.member_id}\n'