A = input("введіть перший рядок")
B = input("введіть другий рядок")

count = 0
pos = 0

while True:
    pos = A.find(B, pos)
    if pos == -1:
        break
    count += 1
    pos += 1  

print(count)
