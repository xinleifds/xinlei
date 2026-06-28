def add():
    a = input("请输入第一个数字：")
    b = input("请输入第二个数字：")
    c = int(a) + int(b)
    print("{} + {} = {}".format(a,b,c))
    print(c)
    print(f"{a} + {b} = {c}")
    print(type(c))