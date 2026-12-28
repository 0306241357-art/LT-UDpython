s=input("nhap chuoi: ")
a= s.replace(" ","").lower()
if a==a[::-1]:
    print(True)
else:
    print(False)    