import math

def circle_stats(radius):
    area =  math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference


a, c = circle_stats(3)
print(f"Area: {a:.2f}")
print(f"Circumference: {c:.2f}")
# print(circle_stats(3))

def stats(r):
    area = math.pi * r**2
    return area

value = stats(2.555)
print(f"value {value:.2f}")