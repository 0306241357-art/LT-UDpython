m = int(input("Nhap so m: "))
n = int(input("Nhap so n: "))
gan_nhat = int(input("Nhap so gan nhat: "))
khoang_cach_min = abs(gan_nhat - m)
for _ in range(n - 1):
  x = int(input("Nhap so x: "))
  kc = abs(x - m)
  if kc < khoang_cach_min:
    khoang_cach_min = kc
    gan_nhat = x
print(gan_nhat)
print(khoang_cach_min)