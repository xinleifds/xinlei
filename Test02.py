while True:
    username = input("请输入用户名：")
    if username == "exit":
        break
    password = input("请输入密码：")
    if username == "admin" and password == "123456":
        print("登录成功")
        break
    else:
        print("登录失败,请重新输入用户名和密码")
