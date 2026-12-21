import math
def la_tam_giac(a,b,c):
    return (a>0 and b>0 and c>0) and (a+b>c)and (a+c>b)and (b+c>a)
def tinh_tam_giac(a,b,c):
    chu_vi=a+b+c
    p=chu_vi/2
    dien_tich=math.sqrt*(p*(p-a)*(p-b)*(p-c))
    return chu_vi,dien_tich
def tinh_chi_phi(chu_vi,dien_tich,gia_rao=30000,gia_co=80000):
    tien_rao=chu_vi*gia_rao
    tien_co=dien_tich*gia_co
    tong_chi_phi=tien_co+tien_rao
    return tien_rao,tien_co,tong_chi_phi
