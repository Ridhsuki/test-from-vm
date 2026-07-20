print("="*10+ "welcome to calculator" + "="*10)
operasi = input("masukan (+,-,/,*) : ")
angka_1 = float(input("masukan angka pertama: "))
angka_2 = float(input("masukan angka kedua  : "))

if operasi== "+":
  print(f"hasil : {angka_1 + angka_2}")
elif operasi== "-":
  print(f"hasil : {angka_1 - angka_2}")
elif operasi== "/":
  print(f"hasil : {angka_1 / angka_2}")
elif operasi== "*":
  print(f"hasil : {angka_1 * angka_2}")

print("arigatou")
