#파일을 읽기로 열때는 파일이 존재해야 한다 
#파일을 읽고 쓰는 방식이 모든 하드웨어에 접근하는 방식과 동일하다 
#파일을연다 => 파일읽고 쓰기 => 닫기 
#데이터파일을 읽을때 경로 - 파일의 경로 
#절대경로 C:\내자료\python_workspace1\test\기초\data\데이터파일.txt
#       경로를 나타내는 \ 문자가 파이썬에서 다른 용도로 쓰임 
#       \n  \t  \"
#       \ 이 키의 본래 기능을 무력화 \\
#      C:\\내자료\\python_workspace1\\test\\기초\\data\\데이터파일.txt
#      C:/내자료/python_workspace1/test/기초/data/데이터파일.txt
#      r"C:\내자료\python_workspace1\test\기초\data\데이터파일.txt"
#      r을 붙이면 \를 무력화 시킨다  루트부터 
#상대경로 : 현재 내가 있는 위치로부터
#          .   나임 
#          .. 부모
# f = open("./data/데이터파일.txt", "r")
# data = f.read() #파일을 통으로 읽는다
# print(data)
# f.close() 

# f = open("data/데이터파일3.txt", "r")
# data = f.read() #파일을 통으로 읽는다, str 타입으로 
# print( type(data))
# f.close()  #파일을 닫느다. 파일포인터 - 파일 읽을 위치값이 맨 뒤에 가 있다 

f = open("data/데이터파일3.txt", "r")
data = f.readlines() #반환값이 list타입이다 
print(type(data) )
print(data)
f.close() 


f = open("./data/데이터파일3.txt", "r")
line = f.readline() #반환값이 string 타입임
while line !="":
    print(type(line) )
    print(line)
    line = f.readline() #다음라인을 읽는다
f.close() 


#with 구문 - open하고 with 구문 종료하면 파일 자동 close
with open("./data/데이터파일3.txt", "r") as f:
    data = f.read()
    print(data)
