# 은행 적금 이자는 매월 낸 돈(월납입금)에 연이율과 예치 기간을 곱해 계산하며, 주로 단리 방식이 사용됩니다. 
# 가장 쉬운 공식은 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12)이며, 
# 이는 매달 낸 금액이 만기까지 남은 기간 동안 이자가 붙는 원리를 반영한 것입니다. 
# 이자소득세(15.4%)는 별도로 공제됩니다. 
# 1. 단리식 적금 이자 계산 (가장 일반적)
# 원리: 매월 납입한 금액이 만기까지 남은 개월 수에 비례하여 이자를 받는 방식.
# 공식: 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12).
# 예시: 월 100만 원, 연 5% 금리, 12개월 적금 시
# 총 납입액: 100만 원 x 12개월 = 1,200만 원.
# 총 이자(세전): 100만 원 x 0.05 x {12 x (12+1)} ÷ 24 = 약 325,000원 (계산기로 확인 필요).
# Tip: 처음 낸 돈은 12개월치 이자를, 마지막에 낸 돈은 1개월치 이자를 받는 식입니다. 

# 위 공식을 이용하여, 유저에게 목표금액, 연 이자율, 월 납입금액을 입력 받아, 몇개월을 적금을 들어야 목표금액을 넘을 수 잇는지(세후 기준)를 구하는 프로그램을 만드세요.

# 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12)


# 1. 변수 : 유저 목표금액, 연 이자율, 월 납입금액을 입력 받고

intUserGoal = int(input("적금 목표 금액이 얼마인가요? : "))
intUserMoney = int(input("얼마씩 넣으실 건가요? : "))
floatintRate = float(input("연이자율 : "))/100

# 2. 사용 함수 : 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12) - 세금

intMonth = 0
savings = 0
# 3. 출력값 : 몇개월, 최종금액 

def savedAmount(intUserMoney, totalinterest, intMonth):
    return intUserMoney * intMonth + totalinterest - (totalinterest*0.154)

while True : 
    intMonth += 1
    totalinterest = intUserMoney * floatintRate * (intMonth * (intMonth +1))/24
    result = savedAmount(intUserMoney, totalinterest, intMonth)
    if result >= intUserGoal : 
        savings = int(result)
        break

print(f"{intMonth}개월 적금을 들어야 목표금액{intUserGoal:,}원을 넘을 수 있습니다. 적금액 : {savings:,}")

   