import math
def la_so_chinh_phuong(n):
    if n<0:
     return False
    can=math.isqrt(n)
    return can*can ==n
def la_so_nguyen_to(n):
   if n<2 or n>100:
    return False
   if n in (2,3,5,7):
    return True
   return (n%2!=0) and (n%3!=0)and (n%5!=0) and (n%7!=0)
def main():
   n=int(input.strip())
   print("la_so_chinh_phuong(n)")
   print("la_so_nguyen_to(n)")
   if __name__=="__main__":
     main()
