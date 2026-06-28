# name = input("请输入你的名字：")
# age = int(input("请输入你的年龄："))
# height = float(input("请输入你的身高："))
# print(type(name),type(age),type(height))
# print(f"姓名：{name} 年龄：{age} 身高：{height}")
# print(f"5年后，{name} 的年龄是{age+5}")
# print(f"{name}现在是否成年{age >= 18}")
#
# name = ["小明","小王","小李"]
# print(id( name))
# name.remove("小明")
# print(id( name))
#
# num = 10
# print(id(num))
# num = num + 1
# print(id(num))

#定义一个集合
set1 = {1,2,3,4,5,6,7,8,9,10}
print(id(set1))
set1.add(11)
print(id(set1))
#定义一个元组
tuple1 = (1,2,3,4,5,6,7,8,9,10)
print(id(tuple1))
tuple1 = tuple1 + (11,)
print(id(tuple1))