class Hero:
    # class variabel
    jumlah = 0  # untuk menghitung jumlah hero yang dibuat

    # konstruktor dengan parameter
    def __init__(self, nama, health, power, armor):
        # instance atribut
        self.nama = nama
        self.health = health
        self.power = power
        self.armor = armor
        Hero.jumlah += 1  # menambah jumlah hero setiap objek dibuat

    # method tanpa parameter, dengan return
    def siapaHero(self):
        return f"Hero yang dibuat {self.nama}, memiliki health {self.health}"

    # method dengan parameter, tanpa return
    def healthup(self, up):
        self.health += up

    # method dengan return
    def gethealth(self):
        return self.health

    # method dengan parameter dan return (baru)
    def perbandinganPower(self, hero_lain):
        if self.power > hero_lain.power:
            return f"{self.nama} lebih kuat dari {hero_lain.nama}"
        elif self.power < hero_lain.power:
            return f"{hero_lain.nama} lebih kuat dari {self.nama}"
        else:
            return f"{self.nama} dan {hero_lain.nama} memiliki kekuatan yang sama"

# membuat objek
hero1 = Hero("Saitama", 100, 1000, 100)
hero2 = Hero("Doraemon", 100, 5, 10)
hero3 = Hero("Naruto", 150, 1000, 80)

# cek method-method
print(hero1.siapaHero())
print(hero2.siapaHero())

# method baru yang punya parameter dan return
print(hero1.perbandinganPower(hero2))
print(hero2.perbandinganPower(hero2))
