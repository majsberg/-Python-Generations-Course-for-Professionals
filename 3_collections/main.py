# from collections import namedtuple
#
# Fruit = namedtuple('Fruit', ['name', 'color', 'vitamins'])
#
# lemon = Fruit('lemon', 'yellow', ['B', 'C'])
# carrot = Fruit('carrot', 'orange', ['A', 'B'])
#
# print(lemon)
# print(carrot)

# from collections import namedtuple
#
# Game = namedtuple('Game', 'name developer publisher')
#
# ExtendedGame = namedtuple('ExtendedGame', [*Game._fields, 'release_date', 'price'])
# print(ExtendedGame._fields)

# import pickle
# from collections import namedtuple
#
# Animal = namedtuple('Animal', ['name', 'family', 'sex', 'color'])
# with open("files/data.pkl", "rb") as file:
#     data = pickle.load(file)
#     for animal in data:
#         print(f'name: {animal.name}\nfamily: {animal.family}\nsex: {animal.sex}\ncolor: {animal.color}\n')

# from collections import namedtuple
#
# User = namedtuple('User', ['name', 'surname', 'email', 'plan'])
#
# users = [User('Mary', 'Griffin', 'sonnen@yahoo.com', 'Basic'),
#          User('Brenda', 'Young', 'retoh@outlook.com', 'Silver'),
#          User('Kathleen', 'Lyons', 'balchen@att.net', 'Gold'),
#          User('Pamela', 'Hicks', 'corrada@sbcglobal.net', 'Silver'),
#          User('William', 'Townsend', 'kosact@verizon.net', 'Gold'),
#          User('Clayton', 'Morris', 'berserk@yahoo.com', 'Silver'),
#          User('Dorothy', 'Dennis', 'sequin@live.com', 'Gold'),
#          User('Tyler', 'Walker', 'noahb@comcast.net', 'Basic'),
#          User('Joseph', 'Moore', 'ylchang@sbcglobal.net', 'Silver'),
#          User('Kenneth', 'Richardson', 'tbusch@me.com', 'Bronze'),
#          User('Stephanie', 'Bush', 'neuffer@live.com', 'Gold'),
#          User('Gregory', 'Hughes', 'juliano@att.net', 'Basic'),
#          User('Tracy', 'Wallace', 'sblack@me.com', 'Silver'),
#          User('Russell', 'Smith', 'isaacson@comcast.net', 'Bronze'),
#          User('Megan', 'Patterson', 'hoangle@outlook.com', 'Basic')]
#
# dict_ = dict(zip(['Gold', 'Silver', 'Bronze', 'Basic'], list(range(4))))
# list_ = sorted(users, key=lambda user: (dict_[user.plan], user.email))
# for user in list_:
#     print(f'{user.name} {user.surname}\n  Email: {user.email}\n  Plan: {user.plan}\n')

import csv
import datetime
from collections import namedtuple
from datetime import datetime

with open("files/meetings.csv", "r") as file:
    reader = csv.DictReader(file)
    headers = ('surname', 'name', 'meeting_date', 'meeting_time')
    Friends = namedtuple("Friends", headers)
    friends = [Friends(**i) for i in reader]

friends.sort(key=lambda x: (datetime.strptime(x.meeting_date, "%d.%m.%Y"), datetime.strptime(x.meeting_time, "%H:%M")))
for friend in friends:
    print(friend.surname, friend.name)
