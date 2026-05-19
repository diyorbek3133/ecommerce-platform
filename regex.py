a=input()

a=a[::-1]

r=0
for i in range(len(a)):
    r+=(int(a[i])*(2**i))

print(r)