
def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc


tuoi = int(input())
gia_goc = int(input())

ve_mac_dinh = tinh_gia_ve(tuoi)
ve_gia_moi = tinh_gia_ve(gia_goc=gia_goc, tuoi=tuoi)

print(int(ve_mac_dinh))
print(int(ve_gia_moi))
