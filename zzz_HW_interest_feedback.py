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
# 3. 출력값 : 몇개월, 최종금액 

# 총이자 공식
#★★★ 여기 공식에 들어가는 intMonth가 0이라서 잘못된 값이 SavedAmount 함수에 들어가는게 문제네
totalinterest = intUserMoney * floatintRate * (intMonth * (intMonth +1))/24 


# 함수 사용법
# def fucn1(변수1, 변수2, 변수3) :
#   return 변수1 * 변수2 * 변수3
# 일때 fucn1(변수1, 변수2, 변수3) 는 (변수1 * 변수2 * 변수3) 과 같다
# 
# ex) 
# intNum = fucn1(1, 2, 3)
# intNum 은 1*2*3 이니 intNum == 6



# 원금 + 총이자 공식 이구나?
# def SavedAmount(intUserMoney, totalinterest, intMonth):
def SavedAmount(intUserMoney, totalinterest, intMonth):
    #★ 총이자 공식 추천위치
    return intUserMoney * intMonth + totalinterest - (totalinterest*0.154 )
# 위 수식을 보면 [월납부금액 * 증가개월수 + 총이자값 - 총이자값 * 0.154] 인데
# 코딩에서는 나눗셈 곱셈 우선 연산이 없을 경우도 있어서 뒷부분을 괄호로 감싸서
# [월납부금액 * 증가개월수 + 총이자값 - (총이자값 * 0.154)] 로 하면 좋을거 같아

while True : 
    intMonth += 1
    #★ 총이자 공식 추천위치    
    SavedAmount (intUserMoney, totalinterest, intMonth)  # 이부분은 함수만 호출하고 값은 따로 변수에 저장안해서 사용되지 않는 줄이 됐어, 여기줄은 지우면 될거 같은데?
    result = SavedAmount(intUserMoney, totalinterest, intMonth) #★ 이부분처럼 사용하는게 맞아 totalinterest(총이자값) 이 상위변수로 정의돼 있어서 0개월일때 값만 들어가는게 고칠부분!
    if result > intUserGoal : 
        # 여기부분에서 받는금액이랑 필요개월수 받는게 좋은데 필요개월수는 (intMonth) 로 받은거 같으니까
        # 받는금액(result)만 상위변수에 추가해서 받자
        break

print(intMonth)
# 여기서 필요개월수(intMonth)은 잘 출력했으니까 받는금액만 추가하자