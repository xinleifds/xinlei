num = 10
def add():
    print(num)
    ans = 10
def add1():
    global  num
    num = 200
    print(num)
add()
add1()
add()
