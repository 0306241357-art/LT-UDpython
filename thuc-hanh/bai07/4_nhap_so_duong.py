while True:
    try:
        n=int(input())
    except ValueError:
        print("sai kieu")
        continue
    if n<=0:
        print("sai gia tri")
        continue
    break
print(n)


