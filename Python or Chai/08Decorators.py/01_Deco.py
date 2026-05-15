def hello():
    print("Hello, World")

def greet(fx):
    def mfx():
        print("Goob Morning")
        fx()
        print('Thanks for usning this fncs')
    return mfx

@greet
def add(a, b):
    print(a+b)

hello()

