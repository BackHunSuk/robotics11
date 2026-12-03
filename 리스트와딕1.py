persons = [
    {"name":"홍길동", "age":23},
    {"name":"임꺽정", "age":33},
    {"name":"장길산", "age":27},
    {"name":"고길동", "age":42},
]

print( persons[0]["name"], persons[0]["age"])
print( persons[1]["name"], persons[1]["age"])
print( persons[2]["name"], persons[2]["age"])
print( persons[3]["name"], persons[3]["age"])

for i in range(0, len(persons)) :
    print( persons[i]["name"], persons[i]["age"])


# range(start, end , 증감치)  start -> 증가 또는 감소 -> end에 도달할때까지 집합을 만들어 낸다 
print( range(0, 10))
print( list(range(0, 10)))

for per in persons:
    print(per["name"], per["age"]) 

