from classEx2 import Snack

import json

nutrition = {"나트륨" : "200mg", "탄수화물" : "18g"}
snack1 = Snack(productName="새우깡", weight =500.0, price=2500, nutrition=nutrition)

snack1.displayInfo()

snack2 = Snack(productName="감자깡", weight=40.0, price=1200)

snack2.displayInfo()

snacks = []
snacks.append(snack1)
snacks.append(snack2)

for s in snacks : 
    s.displayInfo()
    print(s.to_dict())


# snack1, snack2를 리스트묶어서 모든 과자객체를 하나의 json으로 표현

print(json.dumps([s.to_dict() for s in snacks ], ensure_ascii=True, ))