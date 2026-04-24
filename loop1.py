#30 days of python - day 10,exercise 1

#Q1
for i in range(11):
    print(i)

i = 0
while i <= 10:
    print(i)
    i += 1

#Q2
for i in range(10, -1, -1):
    print(i)

i = 10
while i >= 0:
    print(i)
    i -= 1

#Q3
for i in range(1, 8):
    print('#' * i)

#Q4
for i in range(8):
    for j in range(8):
        print('#', end=' ')
    print()

#Q5
for i in range(11):
    print(f"{i} x {i} = {i*i}")

#Q6
items = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']

for item in items:
    print(item)

#Q7
for i in range(101):
    if i % 2 == 0:
        print(i)

#Q8
for i in range(101):
    if i % 2 != 0:
        print(i)