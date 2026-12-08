users = {"liming": {"age": 30, "city": "Beijing"},
         "zhangsan": {"age": 25, "city": "Shanghai"},
         "lisi": {"age": 35, "city": "Guangzhou"}}
for username, user_info in users.items():
        print(f"\nusername:{username.title()}")
    
        age = user_info["age"]
        city = user_info["city"]
        print(f"Age: {age}, \nCity: {city}")   

