print("hello world")

name="Chandana D"
age=22
print("my name is:" + name)
print("my age is:" + str(age))

a=10
b=20
sum=a+b
print(sum)

a=9
for i in range(a):
    print(i)

    if i%2==0:
        print("positive")
    else:
        print("negative")

def check_even_odd(num):
    if num%2==0:
       return "Even"
    else:
       return "Odd"
    
print(check_even_odd(45))

a=10
b=50
c=6

if a>b and a>c:
   print("Largest number is",a)
elif b>c and b>a:
   print("Largest number is",b)
else:
    print("Largest number is",c)

print("First largest number is", max(a, b, c))
print("Second largest number is", sorted([a, b, c], reverse=True)[1])

a=20
b=10

a, b=b, a
print("Value of a:",a)
print("Value of b:",b)

i=40
if i%5==0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")

for i in range(1, 11):
    print(i)

i=0
while i<=5:
    print(i)
    i+=1