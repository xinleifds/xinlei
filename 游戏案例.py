# 获取随机数
# import random
# num = random.randint(1,10)
# print(num)
# print(type(num))
#游戏：石头剪刀布
import random
ans = random.randint(1,3)
que = int(input("请输入你的出拳（1是石头，2是剪刀，3是布）："))
if ans == 1:
    print("电脑出的是石头")
elif ans == 2:
    print("电脑出的是剪刀")
elif ans == 3:
    print("电脑出的是布")
if que == 1:
    print("你出的是石头")
elif que == 2:
    print("你出的是剪刀")
elif que == 3:
    print("你出的是布")
if ans == que:
    print("平局")
elif ans == 1:
    if que == 2:
        print("你输了")
    elif que == 3:
        print("你赢了")
elif ans == 2:
    if que == 1:
        print("你输了")
    elif que == 3:
        print("你赢了")
elif ans == 3:
    if que == 1:
        print("你输了")
    elif que == 2:
        print("你赢了")