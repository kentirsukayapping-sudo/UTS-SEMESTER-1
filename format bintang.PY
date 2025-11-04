print("soal nomor 1 : ")
rows = 5
for i in range(rows * 2):
    print("*", end = " ")
print()
for i in range(rows):
    for j in range(rows - i):
        print("*", end = " ")
    for j in range(i *2):
        print(" ", end= " ")
    for j in range(rows - i):
        print("*", end= "  ")
    print()

print("soal nomor 2 :")
rows = 6
for i in range(rows):
    for j in range(rows - i - 1):
        print(" ",  end=" ")
    for k in range(2 * i + 1):
        print("*", end=" ")
    print()

print("soal nomor 3 :")
rows =  3 
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end=" ")
    for k in range(i):
        print("*", end= " ")
    print()

print("soal nomor 4 :")
rows = 5
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end= " ")
    for j in range((rows - i) * 2):
        print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(rows * 2):
    print("*", end=" ")
print()

print("soal nomor 5 :")
rows = 5
for i in range(rows, 0, -1):
    for j in range(rows - 1):
        print(" ", end=" ")
    for k in range(2 * i - 1):
        print("*", end=" ")
    print()

print("soal nomor 6 :")
rows = 3
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end=" ")
    for k in range(i):
        print("*", end=" ")
    print()
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print() 

print("soal nomor 7 :")
for i in range(rows, 0, -1):
    for j in range(rows - i):
        print(" ", end=" ")
    for k in range(i):
        print("*", end=" ")
    print()
for i in range(2, rows+ 1):
    for j in range(rows - i):
        print(" ",end=" ")
    for k in range(i):
        print("*",  end=" ")
    print()

print("soal nomor 8 :")
rows = 9
for i in range(rows):
    print("0", end=" ")
    for j in range(rows):
        print("*", end=" ")
    print()
for i in range(rows + 1):
    print("0", end=" ")
print()

print("soal nomor 9 :")
blocks = 5 
for i in range(blocks):
    print("*" * 10)
    print("0")
print("0" * 10)
print("0")

print("soal nomor 10 :")
rows = 5 
for i in range(rows, 1, -1):
    for k in range(i):
        print("*", end=" ")
    print()
for i in range(1, rows +1):
    for k in range(i):
        print("*", end=" ")
    print()

print("soal nomor 11 :")
rows = 5
cols = 10
print("0" * 10)
print("0")
for i in range(rows):
    print("*" * cols)
    print("0")

print("soal nomor 12:")
rows = 5
cols = 10
print("0" * 10)
print("0")
for i in range(rows):
    print("*" * cols)
    print("0")

print("soal nomor 13:")
rows = 6
cols = 7
for i in range(rows):
    zeros = 1 + 1 
    stars = cols - zeros 
    print("0" * zeros + "*" * stars)

print("soal nomor 14:")
rows = 6
cols = 7
for i in range(rows, 0, -1):
    zeros = i
    stars = cols - zeros 
    print("*" * stars + "0" * zeros)

print("soal nomor 15:")
rows = 6 
cols = 7 
for i in range(1, rows + 1):
    stars = i 
    zeros = cols - stars 
    print("0" * zeros + "*" * stars) 

print("soal nomor 17 :")
rows = 6 
cols = 7 
for i in range(): 




