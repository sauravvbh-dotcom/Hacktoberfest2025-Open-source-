# Your code here
a, b, c = map(int, input().split())

time1 = abs(a - 1)
time2 = abs(b - c) + abs(c - 1)

if time1 < time2:
    print(1)
elif time2 < time1:
    print(2)
else:
    print(3)
