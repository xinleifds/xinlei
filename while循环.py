i = int(input("请输入数字："))
while i < 100:
    print(i)
    i = i + 1
print(i)

#1-n整数求和
n = int(input("请输入你要加到哪里: "))
i = 1
ans = 0
while i <= n:
    if i % 2 == 0:
        ans = ans + i
    i = i + 1
print(ans, i)

count = 10
i = 1
while count > 0:
    print(f"这是第{i}次循环")
    i = i + 1
    if i == 100:
        break

