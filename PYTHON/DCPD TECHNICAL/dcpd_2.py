"""
temp =int(input("Enter Temperature in °C "))
if temp>=35 and temp<=40:
    print("Sunny Weather Today")
elif temp==40 and temp<=50:
    print("Extreme Hot Today")
elif temp>=0 and temp<=10:
    print("Extreme Cold Today")
elif temp>=11 and temp<=20:
    print("Cold Weather Today")
else:
    print("Normal Weather")
"""
"""
i=5
name="Daksh"
while i>=1:
    print(name)
    i-=1
"""
"""
star="*"
for i in range(10,1,-1):
    print(star*i)
    i-=1
"""
"""
for i in range(0,20,2):
    print(i)
"""
"""
star="0"
for i in range(10,1,-1):
    print(star*i)
"""
n=int(input("number"))
fact=1
for i in range(1,n+1):
    fact=fact*i
    i-=1
print(fact)
   