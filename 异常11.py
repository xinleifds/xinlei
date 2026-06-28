try:
    a = int(input("请输入数字a："))
    print("输入的是整数：",a)
except Exception as e:
    print("输入的不是整数",e)
else :
    if a%2 == 0:
        print("偶数")
    else:
        print("奇数")
finally:
    print("程序结束")
