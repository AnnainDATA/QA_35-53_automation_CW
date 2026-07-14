# ------------------------------ lambda - самая маленькая функция
def double(x):
    return x*2
print(double(5))

double_lambda = lambda x:x*2 if x>0 else -x
print(double_lambda(5))

add=lambda a,b: a+b
print(add(3,4))

is_even=lambda n:n%2==0
print(is_even(7))
print(is_even(10))



