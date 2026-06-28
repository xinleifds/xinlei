info = [
    {'username': 'admin', 'password': '123456'}
    , {'username': 'admin1', 'password': '123456'}
]
for i in info:
    for value in i.values():
        print(value)
#生成两个字典
dict1 = {'username': 'admin', 'password': '123456'}
dict2 = {'username': 'admin1', 'password': '123456'}

import random
list1 = []
for i in range(1, 10):
    list1.append(random.randint(1, 100))
print( list1)
set( list1)
print(set(list1))
print(list(set(list1)))
print(list1[1:5])

