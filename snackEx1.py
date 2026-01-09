from classEx2 import Snack

nutrition = {"나트륨" : "200mg", "탄수화물" : "18g"}
snack1 = Snack(productName="새우깡", weight =500.0, price=2500, nutrition=nutrition)

snack1.displayInfo()

snack2 = Snack(productName="감자깡", weight=40.0, price=1200)
snack2.displayInfo()


print(snack2.cnt)

snacks = []
snacks.append(snack1)
snacks.append(snack2)

for s in snacks : 
    s.displayInfo()
