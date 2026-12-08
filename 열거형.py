names = ["지우", "민준", "서연"]
scores = [90, 85, 95]

for i, name in enumerate(names): # 인덱스와 값
    print(i, name)

for name, score in zip(names, scores): # 두 리스트 동시에
    print(name, score)