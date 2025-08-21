# cd=[24,22,12,35,43,45,21]

# print(cd[-3:])
# for i in cd:
#   print(i)
# st= "Hello CD students Let's Learn Python"
# print(st)
# print(st[9:17],st[24:],sep=" ")
# cd=[24,22,12,35,43,45,21]
# print(cd)
# a=sorted(cd)
# b=sorted(cd,reverse=True)
# print(a)
# print(b)
# cd.append(10)
# print(cd,len(cd),sep=" Length is ")
# lst=[]
# n=int(input("Enter the number of elements: "))
# for i in range(n):
#     k=int(input(f"Enter {i+1} value: "))
#     lst.append(k)
# print(lst)
l=[1,34,67,90,45,23,22,12]
evenlst=[]
oddlst=[]
for i in l:
    if i%2==0:
        evenlst.append(i)
    else:
        oddlst.append(i)
print("Even List: ",evenlst)
print("Odd List: ",oddlst)