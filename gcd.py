def gcd(a,b):
    if a==0:
        return b
    return gcd(b%a,a)

print(gcd(40,20))
print(gcd(10,20))