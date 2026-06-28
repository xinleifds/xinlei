#print（数据，变量）
name = "xinlei";
print(name)
print("hello world")
print("fdsfds","fdsfdsf")
#input函数，输入的都当作字符串处理
name = input("请输入你的名字：")
print(name)
print(type( name))
#字符串拼接格式化输出,字符串类型的数据可以直接用加号拼接，但是数字类型数据必须转换成字符串类型才能拼接
name1 = "小明"
age = 18
print(name1 + "今年" + str(age) + "岁")
#format函数格式化输出
print("{}今年{}岁".format(name1,age))
print("{1}今年{0}岁".format(age,name1))
print("{}是{}的年龄".format(age,name1))
#f字符串格式化输出
print(f"{name1}是一个{age}的年轻人")