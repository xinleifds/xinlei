#定义空字典
dic_1= {}
#定义非空字典
dict_2 = {"name":"张三","age":18}
print(dict_2)
print(dict_2["name"])
print(dict_2.get("age"))
dict_2["sex"] = "男"
print(dict_2)
dict_2.pop("sex")
print(dict_2)
for i in dict_2:
    print(i)