import random

numbers = {}

for n in range(1, 6):
    print(n)
    numbers[n] = []
    for x in range(1, 51):
        for y in range(1, 101):
            for z in range(1, 101):
                randn = random.randint(1, 4294967296)
                if random.uniform(0, 100) < 0.01:
                    numbers[n].append(randn)

nums2 = []
for n in range(1, 6):
    try:
        tmp = numbers[n]
        tmp2 = random.randint(0, len(numbers[n]) - 1)
        nums2.append(tmp[tmp2])
    except:
        continue

print(repr(nums2))
input()
