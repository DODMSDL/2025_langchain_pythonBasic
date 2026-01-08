# 1 ~ 45까지의 랜덤한 수 6개를 출력하여 로또 번호를 발생 시키는 프로그램 
# 단, 한 번 나왔던 값은 다시 나올 수 없다. 
# set을 이용하지 않고..?
# 단, 로또 추첨이 되었던 번호인지 아닌지 판단하는 함수 isDuplicate()를 작성하여, 
# 그 함수를 이용하는 방식으로 프로그램 작성하세요. 

import random

# 1. 함수 정의 : 로또 추첨이 되었던 번호인지 아닌지 판단하는 함수 isDuplicate()

lottoNumList = []

def isDuplicate(lottoNumber) :
    return lottoNumber in lottoNumList 
    
# 2. 1 ~ 45까지의 랜덤한 수 6개를 출력

while len(lottoNumList ) < 6 : 
    lottoNumber = random.randrange(1, 46)
    # 3. isDuplicate() 이용해서 중복이면 재출력
    if isDuplicate(lottoNumber) :
        continue
    else : 
        lottoNumList.append(lottoNumber)

print(lottoNumList)









  
    

        

