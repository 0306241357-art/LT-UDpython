
try:
  n = int(input("nhap n"))
  tong = 0
  for value in map(lambda x: x*x, range(1,n+1)):
    tong+=value
  print(tong) 

  
except ValueError:
  print("loi") 