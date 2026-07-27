inputs = ["12", "ноль", "0", "8",True, "***"]
def devide1(x):
    try:
        return round(100/int(x),2)
    except ValueError:
        return f"Ошибка, ({x}) это не цифра!"
    except ZeroDivisionError:
        return "Ошибка, деление на ноль!"

res=list(map(devide1, inputs))
list(map(print, res))

