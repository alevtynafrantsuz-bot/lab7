def is_empty(sequence):
    return bool(sequence)

a = input("Введіть елементи через пробіл: ").split()
print(is_empty(a))
