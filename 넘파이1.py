#pip install numpy
import numpy as np 

a = [1,2,3,4,5]
b = np.array(a)

print( type(a) )
print( type(b) ) 

print( b *2 + 1) 

c = [] 
for i in a:
    c[i] = a[i] * 2+1
print( c ) 
