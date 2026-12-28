try:
    tu: float= float(input("nhap tu: "))
    mau=float(input("nhap mau: "))
    ket_qua=tu/mau
    print(f"{ket_qua:.2f}")
except ValueError:
    print("Du lieu bi sia")   
except ZeroDivisionError:
    print("khong chia duoc")     