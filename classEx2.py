# Snack(과자) 객체를 만든다.
# Snack은 productName, weight, price라는 속성을 가지고 있다.
# Snack은 displayInfo() 메서드를 가지고있고, displayInfo 메서드를 호출하면 
# 상품명, 종량, 가격이 출력된다.

import json

class Snack :
    """
    변수(타입)
    productName(str)
    weight(float)
    price(int)
    """
    productName = ""
    weight = 0
    price = 0
    cnt = 0 # 과자의 총 갯수 (클래스 변수 : 모든객체가 공유하는 변수)
    qty = 0 
    nutrition = {}
    
    def __init__(self, productName, weight, price, nutrition = {}):
        self.productName = productName
        self.weight = weight
        self.price = price
        self.nutrition = nutrition        
        Snack.cnt += 1        
        
    def displayInfo(self) :
        print(f"상품명 : {self.productName}, 중량 : {self.weight}g, 가격 : {self.price}원, 꽈자갯수 : {Snack.cnt}")       
    
    def to_dict(self) :
        return {"productName" : self.productName, "weight" : self.weight, "price" : self.price, "nutrition" : self.nutrition}
    
    def to_json(self, pretty=False) : 
        return json.dumps(self.to_dict(), ensure_ascii=True, indent = 2 if pretty else None)
    
    
# snack1 = Snack("포카칩",137,1700)
# snack2 = Snack("스윙칩",124,2780)
# snack3 = Snack("허니버터칩",60,1500)

# snack1.displayInfo()
# snack2.displayInfo()
# snack3.displayInfo()

