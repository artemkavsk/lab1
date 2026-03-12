BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
RED = '\u001b[41m'
END = '\u001b[0m'

print('Задание 1')

# Франция
h, w = 12, 30

for y in range(h):
    for x in range(w):
        if x < 10:
            print(f"{BLUE}  {END}", end="")
        elif x < 20:
            print(f"{WHITE}  {END}", end="")
        else:
            print(f"{RED}  {END}", end="")
    print()

# Узор
print('Задание 2')

h, w = 15, 30

for y in range(h):
    for x in range(w):
        if (x + y) % 2 == 0:
            print("  ", end="")
        else:
            print(f"{WHITE}  {END}", end="")
    print()

print('Задание 3')

# y = x^2
h, w = 25, 10

for y in range(h, -1, -1):
    for x in range(w + 1):
        if x * x == y:
            print(f"{BLUE}  {END}", end="")
        else:
            print("  ", end="")
    print()

print('Задание 4')

nums = [float(x) for x in open('sequence.txt').read().split()]

less = sum(x < 0 for x in nums)
greater = sum(x > 0 for x in nums)
total = len(nums)

print(f'Положитель: {less}')
print(f'positive: {greater}')
print()
RED_TXT = '\u001b[31m'
BLUE_TXT = '\u001b[34m'
print(f'{RED_TXT}negative{END} ({less}) {less * 100 / total:.2f}% {RED}{" " * less}{END}')
print(f'{BLUE_TXT}positive{END} ({greater}) {greater * 100 / total:.2f}% {BLUE}{" " * greater}{END}')

