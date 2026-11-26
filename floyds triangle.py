print("floyds triangle (1):")
n = int(input("number of roes needed:"))
num=1
for i in range(n):
    for j in range(i+1):
        print(num,  end=" ")
        num= num+1
    print()
    