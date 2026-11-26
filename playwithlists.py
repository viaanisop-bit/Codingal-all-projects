L = [4,5,1,2,9,7,10,8]
print("original :", L)
count = 0
for i in L:
    count+=1
avg = count/len(L)
print("sum =", count)
print("average = ", avg)
L.sort()
print("samllest element is:", L[0])
print("largest elment is:", L[-1])