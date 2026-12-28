mat_khau=input("nhap mat khau: ")
co_chu_hoa=False
co_chu_thuong=False
co_chu_so=False
co_dau_cach=False
for ky_tu in mat_khau:
    if ky_tu.isupper():
        co_chu_hoa=True
    elif ky_tu.islower():
        co_chu_thuong =True
    elif ky_tu.isdigit():
        co_chu_so=True
    elif ky_tu==" ":
        co_dau_cach=True
if len(mat_khau)>=8 and co_chu_hoa and co_chu_thuong and co_chu_so and not co_dau_cach:
    print("Dat")
else:
    print("khong dat")                    
         