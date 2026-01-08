import random

def isDuplicate(lotto, i):
    i = 0 
    while i < len(lotto) :
        if lotto [i] == num : 
            return True
        i += 1
    return False

lotto = [] # 로또 번호 저장될 리스트 

while len(lotto) < 6 : # 로또 번호가 6개가 저장될 때까지 반복
    num = random.randint(1, 45) # 1 ~ 45까지의 랜덤 번호 추첨
    print(isDuplicate(lotto,num))
    if isDuplicate(lotto, num) : 
        continue
    else : # 중복되지 않음 
        lotto.append(num) #저장

lotto.sort()        
print('이번 주 로또 번호 : ', lotto)