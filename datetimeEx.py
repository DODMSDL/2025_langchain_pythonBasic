# 날짜를 사용자에게 입력 받는다. (년(4자리)/월/일 형식)
# 오늘 날짜까지 몇일 지났는지 출력한다. 

from datetime import datetime, date, time, timedelta

input_date = input("년(4자리)/월/일 형식으로 날짜를 입력하세요 >> ")

# dt = datetime.strptime(f"{input_date[0:4]}-{input_date[5:7]}-{input_date[8:10]}","%Y-%m-%d")
# today = date.today()
# print(today - dt.date())

tmpList = input_date.split('/')
userInputDate = date(int(tmpList[0]), int(tmpList[1]), int(tmpList[2]))
print(userInputDate)

today = date.today()

diffDays = (today - userInputDate).days
print(diffDays, "일 지났습니다!")


