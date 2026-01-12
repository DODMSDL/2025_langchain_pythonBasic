# with open 으로 피일작성
with open("data.txt", "a", encoding="utf-8") as f : 
    f.write("자동으로 close 됩니다\n")
    f.write("실무에서 즐겨찾기 하시면 좋습니다\n")

print("저장완료")