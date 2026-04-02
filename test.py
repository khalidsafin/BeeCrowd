# for i in range(10):
#     print(i)

# name = input().title()
# name1 = input().upper()
# name2 = input().lower()

# print(name)
# print(name1)
# print(name2)

# LII = [1,2,3,4,5,6]
# X = 6
# for i in range(1, len(LII)- 1):
#     print(LII[i])
# for i in range(0,1):
#     print(i)


# squar = lambda x : x ** 2
# sum = lambda x, y : x + y

# print(squar(3))
# print(sum(2, 3))

# def hello():
#     print("Hello world")


def hello(to="world"):
    print("hello,", to)

hello()
name = input("What's your name? ").strip().title()

hello(name)