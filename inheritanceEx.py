class Car : #슈퍼클래스
    speed = 0
    def upSpeed(self, value) :
        self.speed += value
        print('현재 속도(슈퍼클래스) : %d' % self.speed)

#서브 클래스
class SportsCar(Car) :
    def __init__(self, name) :
        self.__name = name
    
    #def upSpeed() 부모 클래스로부터 상속 받음
    
    # 메서드 오버라이딩 : 부모 클래스로 상복 받은 메서드를 재정의
    def upSpeed(self, value) :
        self.speed = self.speed + value * 1.15
        print('현재 속도(자식 클래스) : %d' % self.speed)
    
    
SportsCar1 = SportsCar("나의 스포츠카")
SportsCar1.upSpeed(50)
