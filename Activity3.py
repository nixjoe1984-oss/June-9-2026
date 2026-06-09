weather=(1,0,1,0,1,1,0)
sc=0
rc=0
for i in range(0,7):
    if (weather[i]==0):
        sc+=1
    else:
        rc+=1
if (sc>rc):
    print("Good weather")
else:
    print("Bad weather")