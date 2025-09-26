import numpy as np
x=input("what is your name? ")

print ("welcome "+ x)
y=  int(input("what is your grade? "))
if y<50:
    print("week")

if y>= 50 and y<65:
    print("acseept")

elif y>=65 and y<75:
    print("good")

elif y>=75 and y<85:
    print(" very good")

elif y>=85:
    print("excellent")
else :
    print("week")

print ("congratulation "+x)
o=np.array([[1,12,8],[5,5,6]])
print(o.shape)
print(o.ndim)
print(o.dtype)


