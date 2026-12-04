# Đọc hai số nguyên từ bàn phím
so_vo = int(input())
suc_chua = int(input())

# Tính số thùng đầy, số vở lẻ và kiểm tra phần lẻ
thung_day = so_vo // suc_chua
vo_le = so_vo % suc_chua

print(thung_day, vo_le, vo_le > 0)