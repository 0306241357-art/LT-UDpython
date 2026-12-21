

def tach_so(n):
    tram=n//100
    chuc=(n//10)%10
    don_vi=n%10
    dao_nguoc=don_vi*100+chuc*10+tram
    tong=don_vi+chuc+tram
    return dao_nguoc, tong

def la_so_doi_xung(n):
    dao_nguoc, _=tach_so(n)
    return n==dao_nguoc

def la_so_armstong(n):
    tram=n//100
    chuc=(n//10)%10
    don_vi= n%10
    return (tram**3 +chuc**3 + don_vi**3)==n

def main():
 try: 
    n=int(input.strip())
    if(n<100 or n>999):
        print("Du lieu khong hop le")
        return 
 except ValueError:print("Du lieu khong hop le")
    
 return

 dao_nguoc, tong=tach_so(n)
 print(dao_nguoc)
 print(tong)
 print(la_so_doi_xung(n))
 print(la_so_armstong(n))
 if __name__=="__main__":
     main()


