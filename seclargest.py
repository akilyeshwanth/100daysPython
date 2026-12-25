s=[4,7,2,7,5]
st=s[0]
n= None
for b in s:
    if b<st:
        n=st
        st=b
    elif b<st and (n is None or b> n):
        n=b
print("Second largest:",n)

