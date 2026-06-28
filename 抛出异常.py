def input_password():
    password = input("请输入你的密码：")
    e = Exception("密码长度大于等于8")
    if len(password) >= 8:
        return  password
    else:
        raise e


try:
    password = input_password()
    print(password)
except Exception as e:
    print(e)