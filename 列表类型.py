var_list = ["时间","地点","内容"]
print(var_list[0])
print(var_list[1])
print(var_list[2])
print(len(var_list))
var_list.append("天气")
print(var_list)
var_list.insert(1,"温度")
print(var_list)
var_list[0] = "修改时间"
print(var_list)
var_list.pop(1)
print(var_list)
var_list.remove("内容")
print(var_list)
var_list.append("内容")
print(var_list)

list1 = ["1","2","3"]
list2 = ["4","5","6"]

print(list1+list2)
print(list2)

list1.extend(list2)
print(list1)
print(list2)

list3 = ["1","2","3"]
list3.reverse()
print(list3)


#生成一个无序列表
list4 = [2,43,423,423,6546,134,5,745,3454]
list4.sort(reverse= True)
print(list4)

#列表的嵌套
list5 = [["1","2","3"],["4","5","6"],["7","8",["9","10","11"]]]
print(len(list5))
print(list5[0][1])
print(list5[2][2][1])

phone = ["12345678901","12345678902","12345678903"]
for i in phone:
    if i == "12345678909":
        print(i)
        continue
    
