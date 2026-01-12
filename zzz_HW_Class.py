# 아래는 문제만 5개입니다. (입문자용, 클래스 기초 + 생성자 + 메서드 작성 수준)

# 1) BankAccount (계좌 클래스)
#    •   클래스명: BankAccount
#    •   속성: owner(예금주), balance(잔액)
#    •   생성자: owner, balance(기본값 0)
#    •   메서드
#    •   deposit(amount) : 잔액에 입금
#    •   withdraw(amount) : 잔액에서 출금 (잔액 부족이면 출금하지 않기)
#    •   info() : "홍길동님의 잔액: 10000원" 형태 문자열 반환

class BankAccount :

    def __init__(self, owner , balance) : 
        self.owner = owner
        self.balance = balance
    
    def deposit(self, balance) :
        self.balance += balance
        print(f"{self.owner}님의 잔액: ", self.balance )
        
    def withdraw(self, balance) :
        if self.balance - balance >=0 : 
            self.balance -= balance
        else : 
            self.balance = 0 
        print(f"{self.owner}님의 잔액: ", self.balance )
        
myMoney1 = BankAccount(owner = "홍길동",balance = 0)
myMoney1.deposit(10000)

# 2) Student (학생 성적 클래스)
#    •   클래스명: Student
#    •   속성: name, scores(정수 리스트)
#    •   생성자: name, scores
#    •   메서드
#    •   total() : 총점 반환
#    •   average() : 평균 반환
#    •   is_pass() : 평균이 60 이상이면 True, 아니면 False

        
class Student:
    

    def __init__(self, name, scores = []):
        self.name = name
        self.scores = scores
        self.totalScores = 0
        self.averageScore = 0

    def total(self):
        self.totalScores = sum(self.scores)
        return self.totalScores

    def average(self):
        self.averageScore = self.totalScores / len(self.scores)
        return self.averageScore
        
    def is_pass(self) :
        if self.averageScore >= 60 :
            print("합격입니다.")
        else : 
            print("불합격입니다.")

myStudent1 = Student(name = "홍길동", scores = [20, 30, 50])  
myStudent1.is_pass()
        

# 3) Rectangle (사각형 클래스)
#    •   클래스명: Rectangle
#    •   속성: width, height
#    •   생성자: width, height
#    •   메서드
#    •   area() : 넓이 반환
#    •   perimeter() : 둘레 반환
#    •   is_square() : 정사각형이면 True, 아니면 False

class Rectangle :
    
    def __init__(self, width, height) :
        self.width = width
        self.height = height
        
    def area(self) :
        self.area = self.width * self.height
        
    def perimeter(self) :
        self.perimeter = 2 * self.width + 2 * self.height    
         
    def is_square (self) :
        if self.width == self.height : 
            print("정사각형 입니다.")
        else : 
            print("정사각형이 아닙니다.")
                  
myRectangle1 = Rectangle(width = 30, height = 10)  
myRectangle1.is_square()

    






# 4) Car (자동차 클래스)
#    •   클래스명: Car
#    •   속성: model(모델명), fuel(연료량)
#    •   생성자: model, fuel(기본값 0)
#    •   메서드
#    •   refuel(amount) : 연료량 증가
#    •   drive(distance) : distance만큼 주행 시도
#    •   규칙: 1km 주행에 연료 1 소모
#    •   연료가 부족하면 주행하지 않기
#    •   status() : 현재 모델명과 연료량을 문자열로 반환


# 5) TodoList (할 일 목록 클래스)
#    •   클래스명: TodoList
#    •   속성: owner, todos(문자열 리스트)
#    •   생성자: owner (todos는 빈 리스트로 시작)
#    •   메서드
#    •   add(task) : 할 일 추가
#    •   remove(task) : 할 일 삭제 (없으면 삭제하지 않기)
#    •   show() : 할 일 목록을 보기 좋게 문자열로 반환 (예: 번호 붙여 출력)