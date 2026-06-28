from api.login import login
test_data = [
    {"name": "张三", "age": 18},
    {"name": "张同意", "age": 18}
]
for i in test_data:
    username = i["name"]
    age = i["age"]
    result = login(username)
    if username == "张三":
        assert "账号成功" == result
    else:
        assert "账号失败" == result
