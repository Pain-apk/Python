from  array import *
import numpy as np

val = array('i',[10,20,30,40,50])
print(val)
for i in range(0,5):
    print(val[i], end = " ")
for x in val:
    print(x)
val.insert(2,12) #element will be added, rest elements will be shifted
val.append(70)
CopyArray = array(val.typecode, (x for x in val)) #val.typecode returns typecode of val and x for x in val will iterate and save values of val
val[2] = 30 #reassign element at an index
nar = np.array[(1,2,3),(4,5,6)]