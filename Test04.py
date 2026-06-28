Pnumber = input("请输入你的手机号码：")
password = input("请输入你的密码：")
sure = input("请输入你的验证码：")
Pnumber.strip()
password.strip()
sure.strip()
if Pnumber == " ":
    print("手机号码不能为空")
elif password == " ":
    print("密码不能为空")
elif sure == " ":
        print("验证码不能为空")
if Pnumber.isdigit() and len(Pnumber) == 11:
    print("手机号码格式正确")
else:
    print("手机号码格式错误")
if sure.lower() == "8888":
    print("验证码正确")
else:
    print("验证码错误")
if Pnumber == "13488888888":
    print("正确")
    if(password == "123456"):
        print("密码正确")
        if sure.lower() == "8888":
            print("登录成功")
        else:
            print("验证码错误")
    else :
        print("密码错误")
else:
    print("手机号错误")
