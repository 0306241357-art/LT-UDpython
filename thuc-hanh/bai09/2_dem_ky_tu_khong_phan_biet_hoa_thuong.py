cau =input("nhap cau: ").lower()
ky_tu=input("nhap ky tu: ").lower()
dem=0
for c in cau:
    if c==ky_tu:
        dem+=1
print(dem)
