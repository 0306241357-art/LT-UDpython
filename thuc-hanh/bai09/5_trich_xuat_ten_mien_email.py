email= input("nhap email: ").strip()
i= email.find("@")
if 0<i< len(email)-1:
    print(email[i+1:].lower())
else:
    print("khong hop le")    