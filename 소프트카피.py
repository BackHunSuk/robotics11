a = [10,20,30,40,50,60,70,80,90,100]
b = a #soft copy가 일어난다
#b[9] =-10
#print("a = ", a)
#print("b = ", b)

b = [  i for i in  a] #hard copy 
b[9] = -10
print("a = ", a)
print("b = ", b)


b = [  2*i for i in  a] #hard copy 
b[9] = -10
print("a = ", a)
print("b = ", b)

b = [  2*i for i in  a if i%2==0] #hard copy 
print("a = ", a)
print("b = ", b)