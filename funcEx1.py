a = int(input("a 입력 >> "))
b = int(input("b 입력 >> "))
inputOperator = (input("연산자를 입력하세요 >>> "))


def mySum(list) :
    print(list)
    list[0] = 10
    return list

def myCalculator (inputOperator, a, b) :
    if inputOperator == "+" :
        return a + b
    elif inputOperator == "-" :
        return a - b
    elif inputOperator == "/" :
        if b == 0 :
            return "나눌 수 없음"
        else :
            return a / b
    elif inputOperator == "*" :
        return a * b
    else : 
        return "연산자 정의되지 않음"

print(myCalculator(inputOperator,a, b))


list = [1, 2, 3, 4, 10]
print(mySum(list))