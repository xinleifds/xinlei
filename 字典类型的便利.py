dict = {"name":"张三","age":18,"sex":"男"}
#遍历键
for i in dict:
    print(i)
#另一种方法
for i in dict.keys():
    print(i)
#遍历值
for i in dict.values():
    print(i)
#遍历键和值
for i,j in dict.items():
    print(i,j)
