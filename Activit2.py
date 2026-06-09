def pali(x):
    c=len(x)-1
    s=0
    while (s<c):
        if (x[s]!=x[c]):
            return False
        s+=1
        c-=1
    return True
x=(1,3,1,3,1)
if (pali(x)):
    print("The tuple is flip flop.")
else:
    print("Tuple is not flipl flop.")