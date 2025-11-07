# oquvchilar = ["xursandbek", "sultonboy", "zafarbek", "muhammadjon"]
# yillar = [14,15,14,20]

# for ism in oquvchilar:
#     print(f"salom {ism} sizning yoshingiz {yillar[0]}")

# print("Shart bajarilsin (a < b)")
# a = int(input("a soniga butun qiymat kiriting :"))
# b = int(input("b soniga butun qiymat kiriting :"))
# sonlar = list(range(a,b+1))
# sonlar.sort(reverse=True)
# print(sonlar)
# print(f"Royhatdagi elementlar soni : {len(sonlar)}")

# birkgkonfet = (100000)
# pul = int(input("Necha kg konfet kerak : "))
# asosiynarx = pul*birkgkonfet
# print(asosiynarx)

# narx = int(input(" 1 kg kanfet narxini kiriting : "))

# sonlar = list(range(0.1,1,0.1))
# for son in sonlar:
#     print(f"{son} klagram kanfetning narxi : {son*narx} so'm")


# print("a < b")
# a = int(input("A soniga butun qiymat kiriting : "))
# b = int(input("B soniga butun qiymat kiriting : "))

#  print(f"A ning malumot tipi = {type(a)}")
#  print(f"B ning malumot tipi = {type(b)}")

# sonlar = list(range(a,b+1))
# for xursadbek in sonlar:
#     print(f"{xursadbek} - sikl : {xursadbek}")
# print(f"Royhatning yigindisi : {sum(sonlar)}")



# print("a < b")
# a = int(input("A soniga butun qiymat kiriting : "))
# b = int(input("B soniga butun qiymat kiriting : "))
# sonlar = list(range(a,b+1))
# print(f"Royhat : {sonlar}")
# kopaytma = 1
# for son in sonlar:
#     kopaytma *= son
# print(f"Royhat elementlari kopaytmasi : {kopaytma}")


# print("a < b")
# a = int(input("A soniga butun qiymat kiriting : "))
# b = int(input("B soniga butun qiymat kiriting : "))
# sonlar = list(range(a,b+1))
# print(f"Royhat : {sonlar}")
# kvadrat = []
# yigindi = 0
# for son in sonlar:
#     kvadrat.append(son**2)
#     yigindi += son**2
# print(f"Darajaga oshgan royhat : {kvadrat}")
# print(f"Darajaga oshgan royaht elementlari yigindisi : {yigindi}")


# n = int(input("N soniga butun qiymat kiriting : "))
# sonlar = list(range(1,n+1))
# yigindi = 0
# korinish = []
# for son in sonlar:
#     i += 1/{son}
#     korinish.append(i)
#     i = 0
#     yigindi += 1/son
# print(korinish)
# print(f"Yigindi : {yigindi}")



# n = int(input("N soniga butun qiymat kiriting : "))
# sonlar = list(range(0,n+1))
# yigindi = 0
# korinish = []
# i=0
# for i in sonlar:
#     i = f"({i + n})^2"
#     yigindi = yigindi + (i + n)**2
#     korinish.append(i)
    
# print(korinish)
# print(f"Yigindi : {yigindi}")

# 11 - masala

# n = int(input("N soniga butun qiymat kiriting: "))

# yigindi = 0
# korinish = []

# for i in range(n, 2 * n + 1):
#     yigindi += i ** 2
#     korinish.append(f"({i})^2")

# print(" + ".join(korinish))
# print(f"Yig‘indi: {yigindi}")

# 12 - masala

# n = int(input("N soniga butun qiymat kiriting: "))

# kopaytma = 1
# korinish = []

# for i in range(1, n + 1):
#     son = 1 + 0.1 * i
#     kopaytma *= son
#     korinish.append(f"{son:.1f}")  

# print(" * ".join(korinish))
# print(f"Ko‘paytma: {kopaytma}")

# 13 - masala

# n = int(input("n ni kiriting: "))
# S = 0
# is_negative = False
# for i in range(1, n + 1):
#     if is_negative:
#         S -= i * 1.1
#     else:
#         S += i * 1.1
#     is_negative = not is_negative
# print("Yigindi S =", S)


# 14 - masala

# n = int(input("N soniga butun qiymat kiriting: "))

# yigindi = 0
# korinish = []

# for i in range(1, n + 1):
#     son = 2 * i - 1     
#     yigindi += son          
#     korinish.append(str(son))
#     print(f"{i}-qadam: {' + '.join(korinish)} = {yigindi}")

# print(f"\nNatija: {n}^2 = {yigindi}")


# 15 - masala

# a = float(input("a sonini kiriting: "))
# n = int(input("n soniga butun qiymat kiriting: "))

# daraja = 1
# korinish = []

# for i in range(1, n + 1):
#     daraja *= a
#     korinish.append(f"{a}")
#     print(f"{i}-qadam: {' * '.join(korinish)} = {daraja}")

# print(f"\nNatija: {a}^{n} = {daraja}")


# 16 - masala

# a = float(input("a sonini kiriting: "))
# n = int(input("n soniga butun qiymat kiriting: "))

# daraja = 1
# korinish = []

# for i in range(1, n + 1):
#     daraja *= a
#     korinish.append(f"{a}")
#     print(f"a^{i} = {' * '.join(korinish)} = {daraja}")

# for i in range(1, n + 1):
#     print(f"a^{i} = {a ** i}")



 #17-masala
# n = int(input("n ni kiriting: "))
# S = 0
# for i in range(1, n + 1):
#     S += i ** 3
# print("Yig‘indi S =", S)



#18-masala 
# n = int(input("n ni kiriting: "))
# S = 1
# for i in range(1, n + 1):
#     S *= i
# print("Ko‘paytma S =", S)


# 19 - masala

# n = int(input("n ni kiriting: "))
# faktorial = 1
# for i in range(1, n + 1):
#     faktorial *= i
# print(f"{n}! = {faktorial}")


# 20 - masala

# n = int(input("n ni kiriting: "))
# yigindi = 0
# faktorial = 1
# for i in range(1, n + 1):
#     faktorial *= i
#     yigindi += faktorial
# print(f"Yig'indi = {yigindi}")