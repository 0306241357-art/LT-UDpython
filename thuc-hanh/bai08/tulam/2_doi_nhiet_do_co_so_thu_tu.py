n = int(input("nhap n"))
ds_c = range(0, n * 5, 5)
ds_f = map(lambda c: c * 9 / 5 + 32, ds_c)
for stt, f in enumerate(ds_f, start=1):
  print(f"{stt} {f:.1f}")