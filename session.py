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
        return f'This class is in Room: {self.room.room_name} which has a max of {self.room.max_members} members'

    def add_member(self, member):
        member_in_class = False if member not in self.members else True
        if member_in_class:
            print(f'{member}Already in class\n')
        class_full = True if len(self.members)  == self.max_members else False
        if class_full:
            print(f'The class is full\n')
        if not class_full and not member_in_class:
            self.members.append(member)
            print(f'{member}Added to class\n')

    def remove_member(self, member):
        member_in_class = True if member in self.members else False
        if member_in_class:
            self.members.remove(member)
            print(f'{member}Has been removed from class\n')
        else:
            print(f'{member}Not in class\n')

    def __str__(self):
        output = f'==========\n{self.class_type} Class\n{self.start_time} - {self.duration}mins\n==========\nRoom: {self.room}\nTrainer: {self.trainer}\nMembers:\n'
        if len(self.members) > 0:
            for member in self.members:
                output += f'{member}'
        else:
            output += 'No members in class\n'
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