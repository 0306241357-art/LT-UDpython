so_sach = int(input("Số sách: "))
suc_chua = int(input("Sức chứa: "))
thung_day = so_sach // suc_chua
sach_le = so_sach % suc_chua
print(thung_day, sach_le, sach_le > 0)\
#//: Chia lấy phần nguyên, tìm số thùng đầy.
#:% Chia lấy phần dư, tìm số sách còn lẻ.
#sach_le > 0: Kiểm tra xem có cần thêm thùng hay không.