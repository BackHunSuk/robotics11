def isEven(n):
    if n%2==0:
        return True 
    return False 

def toUpper(s):  #소문자를 대문자로 바꿔보자
    #ascii = unicode
    # A - 65     a - 97 둘사이에 32만큼   소문자를 대문자로 -32  대문자를 소문자로 +32 
    temp=""
    for c in s:#hello -> h , e, l , l, o
        if ord(c)>=ord('a') and ord(c)<=ord('z'): #소문자일때 
            c = chr(ord(c)-32)  # 'a' - 97 -32 = 65 => 문자로 바꾼다 
        temp = temp + c
    return temp   

print(__name__)
if __name__ == "__main__":
    print( isEven(4))
    print( isEven(3))
    print(toUpper("I like star 2"))