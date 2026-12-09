#write a program to check if a given number is armstrong number or not
a=input("Enter a number:")
cubes=[]
l=len(a)
for i in a:
    j=int(i)
    c=j**l
    cubes.append(c)
if sum(cubes)==int(a):
    print("Armstrong number")
else:
    print("not an armstrong number")