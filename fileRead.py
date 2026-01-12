# data.txt를 읽기 해보자

f = open("data.txt", "r", encoding="utf-8")

# content = f.read() #파일 내용을 한번에 끝까지 읽어냄. (파일이 크면 메모를 많이 사용)
# 파일이 크다면 큰 파일은 줄 단위로 읽어내는 것이 안전

content = ""
for line in f : 
    content += line.strip()
    


f.close()

print(content)
