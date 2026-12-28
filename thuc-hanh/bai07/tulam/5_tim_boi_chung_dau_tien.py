a = int(input("nhap a"))
b = int(input("nhap b"))

boi_chung = max(a, b)
while boi_chung % a != 0 or boi_chung % b != 0:
  boi_chung += 1

print(boi_chung)