def divide(a, b):
    return a / b

a, b = map(int, input().split())

try:
    result = divide(a, b)
    print(result)
    print("OK")
except ZeroDivisionError:
    print("ZeroDivisionError")
finally:
    print("Done")
    