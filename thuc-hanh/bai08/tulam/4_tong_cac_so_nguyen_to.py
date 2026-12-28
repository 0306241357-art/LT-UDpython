def la_so_nguyen_to(k):
  if k < 2:
    return False
  for i in range(2, int(k**0.5) + 1):
    if k % i == 0:
      return False
  return True


n = int(input("nhap n"))
dem = 0
tong = 0

for i in range(2, n + 1):
  if la_so_nguyen_to(i):
    dem += 1
    tong += i

print(dem)
print(tong)