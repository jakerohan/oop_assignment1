from room import Room
from member import Member
from trainer import Trainer
from session import Session

def test_add_member_to_session(session, member):
    print(f'\n==========\n')
    session.add_member(member)

def test_duplicate_add_member_to_session(session, member):
    print(f'\n==========\n')
    session.add_member(member)
    session.add_member(member)

def test_remove_member_from_session(session, member):
    print(f'\n==========\n')
    session.remove_member(member)

def test_not_in_session(session, member):
    print(f'\n==========\n')
    session.remove_member(member)

def test_session_capacity(session, members_list, member):
    print(f'\n==========\n')
    for mem in members_list:
        session.add_member(mem)
    session.add_member(member)

def test_booking_time_conflict():
    tim = Trainer(4321, "Tim", "hiit")
    room3 = Room('room3', 30)
    session1 = Session('yoga', 'room3', 'tim', '12/05/2026-16:30', '90')
    session2 = Session('yoga', 'room3', 'tim', '12/05/2026-17:30', '60')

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


    yoga_session = Session('yoga', room1a, brooke, '01/06/26-09:00', 60)
    hiit_session = Session('hiit', room1b, tim, '01/06/26-12:00', 60)
    pilates_session = Session('pilates', room1a, sarah, '01/06/26-18:00', 60)
    capacity_session = Session('yoga', room2a, laura, '02/06/26-10:00', 60)

    test_add_member_to_session(yoga_session, emily)
    test_duplicate_add_member_to_session(yoga_session, jake)
    test_remove_member_from_session(yoga_session, emily)
    test_not_in_session(yoga_session, chloe)

    members_list = [ava, william, sophia, james, isabella, lucas, mia, ethan, charlotte, mason, amelia, oliver]
    test_session_capacity(capacity_session, members_list, harper)
    test_booking_time_conflict()

main()
