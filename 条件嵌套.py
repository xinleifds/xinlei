has_ticket = int(input("请输入是否有车票(0或者非0）："))
knife_length = int(input("请输入刀的长度："))
if has_ticket:
    print("请您进站安检")
    if knife_length >= 20:
        print(f"您的刀的长度为{knife_length}，不允许带上车")
    else:
        print("允许带上车")
else:
    print("请勿入内")