class BankHisob:
    def __init__(self, ism, balans=0):
        self.ism = ism
        self.balans = balans

    def pul_qoshish(self, summa):
        if summa > 0:
            self.balans += summa
            print(f"{summa} so'm qo'shildi")
        else:
            print("Noto'g'ri summa")

    def pul_olish(self, summa):
        if summa <= self.balans:
            self.balans -= summa
            print(f"{summa} so'm yechildi")
        else:
            print("Hisobda yetarli mablag' yo'q")

    def hisob_info(self):
        print(f"Egasi: {self.ism}")
        print(f"Balans: {self.balans} so'm")


hisob = BankHisob("Vali", 100000)
hisob.hisob_info()

hisob.pul_qoshish(50000)
hisob.pul_olish(30000)
hisob.pul_olish(200000)

hisob.hisob_info()
