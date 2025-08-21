import random
greatings=["Hello","Hi","Howdy","Hey"]
r1=random.choices(greatings)
print(r1,"DAKSH")
r2=random.choices(greatings,k=10)
print(r2,"DAKSH")
r3=random.choices(greatings,weights=[18,18,10,2],k=10)
print(r3,"DAKSH")
