# 1-misol
class Salom:
    def hello(self):
        print(f"Salom")

    def how_are_you(self):
        self.hello()
        print(f"Qalaysiz?")

    def bye(self):
        self.how_are_you()
        print(f"Xayr!")


s1 = Salom()
s1.hello()
s1.how_are_you()
s1.bye()

# 2-misol
class Sonlar:
    def bir(self):
        print(1)

    def ikki(self):
        self.bir()
        print(2)

    def uch(self):
        self.ikki()
        print(3)

s1 = Sonlar()
s1.bir()
s1.ikki()
s1.uch()

# 3-misol
class Hayvon:
    def ovqat(self):
        print(f"hayvon ovqat yedi")

    def uxla(self):
        self.ovqat()
        print(f"Hayvon uxladi")

    def yur(self):
        self.uxla()
        print(f"Hayvon yuradi")

h1 = Hayvon()
h1.ovqat()
h1.uxla()
h1.yur()


# 4-misol
class Talaba:
    def ism(self):
        print(f"Mening ismim Ali")

    def yosh(self):
        self.ism()
        print(f"men 20 yoshdaman")

    def kurs(self):
        self.yosh()
        print(f"men 2-kursman")

t1 = Talaba()
t1.ism()
t1.yosh()
t1.kurs()

# 5-misol
class Mashina:
    def start(self):
        print(f"Mashina ishga tushdi")

    def drive(self):
        self.start()
        print(f"Mashina harajatlanyapti")

    def stop(self):
        self.drive()
        print(f"Mashina toxtadi")

m1 = Mashina()
m1.start()
m1.drive()
m1.stop()


# 6-misol
class Telefon:
    def yoq(self):
        print(f"Telefon yoqildi")

    def qongiroq(self):
        self.yoq()
        print(f"Qongiroq qilinyapti")

    def ochir(self):
        self.qongiroq()
        print(f"Telefon o'chirildi")

t1 = Telefon()
t1.yoq()
t1.qongiroq()
t1.ochir()

# 7-misol
class Kitob:
    def och(self):
        print(f"Kitob ochildi")

    def oqi(self):
        self.och()
        print(f"Kitob o'qilmoqda")

    def yop(self):
        self.oqi()
        print(f"Kitob yopildi")

k1 = Kitob()
k1.och()
k1.oqi()
k1.yop()

# 8-misol
class Ovqat:
    def tayyorla(self):
        print(f"Ovqat tayyorlandi")

    def ye(self):
        self.tayyorla()
        print(f"Ovqat yeyildi")

    def yuv(self):
        self.ye()
        print(f"Idishlar yuvildi")

v1 = Ovqat()
v1.tayyorla()
v1.ye()
v1.yuv()

# 9-misol
class Dars:
    def boshlash(self):
        print(f"Dars boshlandi")

    def tushuntirish(self):
        self.boshlash()
        print(f"Mavzu tushuntirildi")

    def yakunlash(self):
        self.tushuntirish()
        print(f"Komyuter o'chirildi")

d1 = Dars()
d1.boshlash()
d1.tushuntirish()
d1.yakunlash()

# 10-misol
class Kompyuter:
    def yoq(self):
        print(f"komyuter yoqildi")

    def ishla(self):
        self.yoq()
        print(f"Komyuyter ishlamoqda")

    def ochir(self):
        self.ishla()
        print(f"Komyuter ochirildi")

k1 = Kompyuter()
k1.yoq()
k1.ishla()
k1.ochir()
