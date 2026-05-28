class Session:
    def __init__(self, class_type, room, trainer, start_time, duration):

        self.class_type = class_type
        self.room = room
        self.trainer = trainer
        self.start_time = str(start_time)
        self.duration = str(duration)
        self.members = []
        self.max_members = room.max_members
        self.check_bookings()

    def get_max_members(self):
        return f'this class is in room {self.room.room_name} which has a max of {self.room.max_members} members'

    def add_member(self, member):
        member_in_class = False if member not in self.members else True
        if member_in_class:
            print(f'{member} already in class')
        class_full = True if len(self.members)  == self.max_members else False
        if class_full:
            print(f'The class is full')
        if not class_full and not member_in_class:
            self.members.append(member)
            print(f'{member} added to class')

    def remove_member(self, member):
        member_in_class = True if member in self.members else False
        if member_in_class:
            self.members.remove(member)
            print(f'{member} has been removed from class')
        else:
            print(f'{member} not in class')

    def __str__(self):
        output = f'==========\n{self.class_type} Class\n{self.start_time} - {self.duration}mins\n==========\nRoom: {self.room}\nTrainer: {self.trainer}\nMembers:\n'
        if len(self.members) > 0:
            for member in self.members:
                output += f'{member}'
        else:
            output += 'No members in class'
        return output

    def check_bookings(self):
        time_slots_required = []
        booking_date = self.start_time.split('-')[0]
        booking_time = self.start_time.split('-')[1]
        booking_hour = int(booking_time.split(':')[0])
        booking_minute = int(booking_time.split(':')[1])
        duration_var = int(self.duration)
        duration_count = 0

        while duration_var > 0:
            duration_count += 1
            duration_var -= 30

        time_slot = 0
        if booking_minute == 0:
            time_slot = booking_hour * 2
        else:
            time_slot = booking_hour * 2 + 1

        while duration_count > 0:
            time_slots_required.append(f'{booking_date}-{time_slot + duration_count - 1}')
            duration_count -= 1

        booking_conflict = False
        for i in time_slots_required:
            if i in self.room.bookings:
                print(f'room is booked for that time')
                booking_conflict = True
        for i in time_slots_required:
            if not booking_conflict:
                self.room.bookings.append(i)


class Member:
    def __init__(self, member_id, name, gender, age, ph_number):
        self.member_id = member_id
        self.name = name
        self.gender = gender
        self.age = age
        self.ph_number = ph_number
        self.sessions = []

    def __str__(self):
        return f'name: {self.name} - ID: {self.member_id}\n'


class Trainer:
    def __init__(self, trainer_id,  name, speciality):
        self.trainer_id = trainer_id
        self.name = name
        self.speciality = speciality.lower()
        self.sessions = []

    def __str__(self):
        return f'name: {self.name} - ID: {self.trainer_id}\n'


class Room:
    def __init__(self, room_name, max_members):
        self.room_name = room_name
        self.max_members = max_members
        self.possible_classes = []
        self.sessions = []
        self.SSF_classes_list = ['yoga', 'pilates', 'hiit']
        self.bookings = []

    def get_possible_classes(self):
        return f'Room {self.room_name} can host: {self.possible_classes}'

    def get_bookings(self):
        return f'Current bookings are: {self.bookings}'

    def add_possible_class(self, class_type):
        if class_type.lower() in self.SSF_classes_list:
            if class_type.lower() not in self.possible_classes:
                self.possible_classes.append(class_type.lower())
                print(f'{class_type} class added to room {self.room_name}')
            else:
                print(f'{class_type} is already listed under room {self.room_name}')
        else:
            print(f'{class_type} is not a class provided by Southern Shore Fitness')

    def remove_possible_class(self, class_type):
        if class_type.lower() in self.possible_classes:
            self.possible_classes.remove(class_type.lower())
            print(f'{class_type} class removed from room {self.room_name}')

    def __str__(self):
        return f'{self.room_name}'




def main():
    jake = Member(1111, "Jake", "Male", 36, "0430170380")
    emily = Member(1001, "Emily", "Female", 28, "0412345678")
    liam = Member(1002, "Liam", "Male", 34, "0423456789")
    olivia = Member(1003, "Olivia", "Female", 42, "0434567890")
    noah = Member(1004, "Noah", "Male", 19, "0445678901")
    ava = Member(1005, "Ava", "Female", 25, "0456789012")
    william = Member(1006, "William", "Male", 51, "0467890123")
    sophia = Member(1007, "Sophia", "Female", 31, "0478901234")
    james = Member(1008, "James", "Male", 45, "0489012345")
    isabella = Member(1009, "Isabella", "Female", 22, "0490123456")
    lucas = Member(1010, "Lucas", "Male", 38, "0401234567")
    mia = Member(1011, "Mia", "Female", 29, "0411223344")
    ethan = Member(1012, "Ethan", "Male", 23, "0422334455")
    charlotte = Member(1013, "Charlotte", "Female", 36, "0433445566")
    mason = Member(1014, "Mason", "Male", 27, "0444556677")
    amelia = Member(1015, "Amelia", "Female", 48, "0455667788")
    oliver = Member(1016, "Oliver", "Male", 33, "0466778899")
    harper = Member(1017, "Harper", "Female", 21, "0477889900")
    henry = Member(1018, "Henry", "Male", 56, "0488990011")
    evelyn = Member(1019, "Evelyn", "Female", 39, "0499001122")
    alexander = Member(1020, "Alexander", "Male", 24, "0410012233")
    abigail = Member(1021, "Abigail", "Female", 32, "0421123344")
    daniel = Member(1022, "Daniel", "Male", 41, "0432234455")
    ella = Member(1023, "Ella", "Female", 26, "0443345566")
    matthew = Member(1024, "Matthew", "Male", 60, "0454456677")
    scarlett = Member(1025, "Scarlett", "Female", 30, "0465567788")
    benjamin = Member(1026, "Benjamin", "Male", 47, "0476678899")
    grace = Member(1027, "Grace", "Female", 19, "0487789900")
    jack = Member(1028, "Jack", "Male", 35, "0498890011")
    chloe = Member(1029, "Chloe", "Female", 44, "0409901122")
    samuel = Member(1030, "Samuel", "Male", 53, "0420012233")

    room1a = Room('room1a', 15)
    room1b = Room('room1b', 20)
    room2a = Room('room2a', 12)
    room2b = Room('room2b', 25)
    room3 = Room('room3', 30)

    room1a.add_possible_class('Yoga')
    room1a.add_possible_class('Pilates')
    room1a.add_possible_class('HIIT')
    room1b.add_possible_class('Pilates')
    room1b.add_possible_class('HIIT')
    room2a.add_possible_class('Yoga')
    room2b.add_possible_class('Yoga')
    room2b.add_possible_class('HIIT')
    room3.add_possible_class('HIIT')

    brooke = Trainer(1234, "Brooke", "yoga")
    tim = Trainer(4321, "Tim", "hiit")
    sarah = Trainer(2345, "Sarah", "pilates")
    mike = Trainer(5432, "Mike", "hiit")
    laura = Trainer(3456, "Laura", "yoga")
    ben = Trainer(6543, "Ben", "pilates")
    jess = Trainer(4567, "Jess", "yoga")
    dan = Trainer(7654, "Dan", "hiit")

main()
