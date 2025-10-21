#1.Foydalanuvchidan son kiritishni so‘rab, noto‘g‘ri kiritilsa, dasturni to‘xtatmasdan davom etishini ta’minlash.
try:
    a = int(input("Birinchi sonni kiriting: "))
    b = int(input("Ikkinchi sonni kiriting: "))
    natija = a / b
except ZeroDivisionError:
    print("0ga bo'lish mumkin emas yoki noto'g'ri qiymat kiritildi")
except ValueError:
    print("Notog'ri kiritish iltimos tekishirib yozing")
else:
    print("Natija:", natija)
finally:
    print("Dastur tugadi.")
#2.Ikki sonni bo‘lib natijani chiqarish, agar bo‘linuvchi 0 bo‘lsa, mos keluvchi xatolik xabarini chiqarish.
try:
    a = int(input("Birinchi sonni kiriting: "))
    b = int(input("Ikkinchi sonni kiriting: "))
    natija = a / b
except ZeroDivisionError:
    print("0ga bo'lish mumkin emas")
else:
    print("Natija:", natija)
#3.Listdan indeks bo‘yicha qiymat olish va indeks diapazondan tashqarida bo‘lsa, xatolikni ushlash.
try:
    meninng_listm = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    indeks = int(input("Indeksni kiriting 0dan boshlab sanang va kiritng(0-8): "))
    qiymat = meninng_listm[indeks]
except IndexError:
    print("Indeks diapazondan tashqarida")
except ValueError:
    print("Notog'ri kiritish iltimos tekishirib yozing")
else:
    print("Qiymat:", qiymat)
finally:
    print("Dastur tugadi.")
#4.Fayl ochish jarayonida xatolik yuzaga kelsa, foydalanuvchiga tushunarli xabar chiqarish. 
try:
    fayl_nomi = input("Fayl nomini kiriting: ")
    with open(fayl_nomi, 'r') as fayl:
        kontent = fayl.read()
        print(kontent)
except FileNotFoundError:
    print("Fayl topilmadi. Iltimos, fayl nomini tekshiring.")
else:
    print("Fayl muvaffaqiyatli ochildi.")
finally:
    print("Dastur tugadi.")
#5.O'zgaruvchining turi mos kelmasa (TypeError), xatolikni ushlab, dasturni davom ettirish.
try:
    menning_dasturim = input("Dastur nomini kiriting: ")
    print(menning_dasturim)
    a = menning_dasturim + 10
    natija = a + 5
except TypeError:
    print("Tur mos kelmadi iltimos to'g'ri sonni kiriting")  
else:
    print("Natija:", natija)
finally:
    print("Dastur tugadi.")
print("salom")