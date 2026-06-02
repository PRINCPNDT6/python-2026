def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# print_kwargs(name = "Alice,", power = 'Lazer')
# print_kwargs(name = "Alice")
print_kwargs(name = "Alice,", power = 'Lazer, ', enemy = 'Dr. Jackaal')