odd=set(range(1,10,2))
prime=set()
for i in range(2,10):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        add.prime(i)
print("odd numbees:",odd)
print("prime numbers:",prime)
print("union:",odd.union(prime))
print(
      
