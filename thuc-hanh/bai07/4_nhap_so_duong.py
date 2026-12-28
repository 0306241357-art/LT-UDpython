while True:
    try:
        n=int(input("nhap n"))
    except ValueError:
        print("sai kieu")
        continue
    if n<=0:
        print("sai gia tri")
        continue
    break
print(n)


