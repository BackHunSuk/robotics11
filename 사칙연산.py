# 사용자로부터 2개의 정수 입력받기
#오류 - syntax - 문법적 오류, 시맨틱오류 - 논리적인 에러, 
try: #예외처리 
    num1 = int(input("첫 번째 정수를 입력하세요: "))
    num2 = int(input("두 번째 정수를 입력하세요: "))

    # 사칙연산 수행
    print(f"\n[연산 결과]")
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} * {num2} = {num1 * num2}")

    # 0으로 나누기 방지 처리
    # 숫자 문자 섞어서 출려력 3.6부터 f " {변수명}" 
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2:.2f}")
    else:
        print(f"{num1} / {num2} = 0으로 나눌 수 없습니다.")

except ValueError:
    print("오류: 정수만 입력 가능합니다.")
"""

1  "1"   -  사람입장에서는 같은 거다 
         - 컴퓨터 입장에서 바라보면   키보드로 1을 누르면 숫자 1이 컴퓨터에 입력되지 않는다.  1이라는 키보드 ascii code 49 가 입력된다
            숫자 1로 바꾸려면 49-48   '1'-'0'

           int (input("X=") )    int라는 함수가 "8"- 8로 바꿔준다 
"""
