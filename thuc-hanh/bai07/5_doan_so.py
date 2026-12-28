bi_mat=7
dem=0
while True:
    doan=int(input("nhap n"))
    dem+=1
    if doan<bi_mat:
        print("lon hon")
    elif doan> bi_mat:
        print("nho hon")
    else:
        print("Dung",dem)
        break
           