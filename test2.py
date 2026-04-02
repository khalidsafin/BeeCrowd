# import test

# test.hello()

# def summ(a, b):
#     '''global keyword will update the golbal variable z'''
#     global z
#     z = 1
#     c = a + b
#     return c

# z = 10
# print(summ(2, 3))
# print(z)
# print(summ.__doc__)


def main():
    x = int("What's x? ")
    print("x square is", square(x))

def square(n):
    return n * n


main()

