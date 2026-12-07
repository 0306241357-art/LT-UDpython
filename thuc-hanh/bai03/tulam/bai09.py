so_gio = int(input())

if so_gio <= 0:
    print("Số giờ không hợp lệ")
elif so_gio <= 2:
    print(5000)
else:
    tien_gui_xe = 5000 + (so_gio - 2) * 2000
    print(tien_gui_xe)