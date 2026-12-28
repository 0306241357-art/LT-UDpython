def chuan_hoa_ho_ten(ho_ten):
    cac_tu=ho_ten.split()
    cac_tu_chuan =[tu.capitalize() for tu in cac_tu]
    return " ".join(cac_tu_chuan)
ho_ten =input("nhap ho ten: ")
print(chuan_hoa_ho_ten(ho_ten))