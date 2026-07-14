def greet(name):
    return f"Hi,{name}"
res=greet("Mariia")

print(res)
# ------------------------------
def create_user(name,role="user"):
    return{"name":name,
           "role":role}

print(create_user("Mary"))
print(create_user("Mary", "admin"))
# ------------------------------
def calculate_discount(price,discount_percent=10):
    return price-(price*discount_percent/100)

print(calculate_discount(1000))
print(calculate_discount(1000,25))
# ------------------------------!!!
def add_test_result(name, results=None):
    if results is None:
        results=[]
    results.append(name)
    return results

print(add_test_result('test login'))
print(add_test_result('test logout'))
# ------------------------------
def create_user_1(username, email,role):
    return f"{username} ({email}) - {role}"

print(create_user_1("Mary", "mary@gmail.com", "admin"))
print(create_user_1(role="admin", username="Mary", email = "mary@gmail.com"))
print(create_user_1("Maria",  role="admin", email = "mary@gmail.com"))
# ------------------------------
def total(*args):
    print(type(args),args)
    return sum(args)

print(total(1,2,3))
print(total(10,20))
print(total())
# ------------------------------
def print_scores(student,*scores):
    print(f"Student: {student}")
    print("Scores: ", scores)
print_scores("Anna",90,75,85)
print_scores("Bob",75)
# ------------------------------
# def check_status_code(*codes):
#     for code in codes:
#         assert code == 200
# print(check_status_code(200,200,200))
# print(check_status_code(200,404,200))
# ------------------------------
def print_config(**kwargs):
    print(type(kwargs),kwargs)
print_config(browser="chrome", headless=True, timeout=30)
# ------------------------------
def create_user(**data):
    return data
user=create_user(name="Anna", role="admin")
print(user)
# ------------------------------
def example(a,*args,b=10,**kwargs):
    print(a)
    print(b)
    print(args)
    print(kwargs)
example(1,3,4,name="Anna")
# ------------------------------
def login(username, password):
    print(username,password)
data=["admin","123456"]
login(data[0],data[1])
login(*data)
# ------------------------------
# user={
#     "username":"admin",
#     "password":"123456",
#     "remember_me":True
# }
# login(**user)
# ------------------------------ lambda - самая маленькая функция

