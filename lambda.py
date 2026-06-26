# sum=lambda a,b:a+b
# print(sum(5,4))

# check=lambda x:'positive' if x>0 else 'negative' if x<0 else 'zero'
# print(check(3))
# print(check(-3))

# num=lambda a:a%2==0
# print(num(6))

# a=[1,2,3,4]
# double=list(map(lambda x:x*2,a))
# print(double)

# a=[1,2,3,4,5,6,7,8,9,10]

# square=list(map(lambda x:x**2,a))
# print(square)

# even=list(filter(lambda x:x%2==0,a))
# print(even)

# odd=list(filter(lambda x:x%2==1,a))
# print(odd)

# mul=list(filter(lambda x:x%3==0,a))
# print(mul)

# from functools import reduce
# sum=reduce(lambda acc,y:acc+y,a)
# print("natural num",sum)
# even=list(filter(lambda x:x%2==0,a))
# even=reduce(lambda acc,y:acc+y,even)
# print("even",even)
# odd=list(filter(lambda x:x%2==1,a))
# odd=reduce(lambda acc,y:acc+y,odd)
# print("odd",odd)

func=[lambda arg=x:arg *10 for x in range(1,5)]
for i in func:
    print(i())