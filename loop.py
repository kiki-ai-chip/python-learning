for i in range(1,11):
    print(i)
scores=[85,92,78,90,66]
total=0
for s in scores:
   total=total+s
print("总分",total)
print("平均分",total/len(scores))
print("最高分",max(scores))

for s in scores:
   if s>=90:
    print(s,"优秀")
   elif s>=60:
    print(s,"及格")
   else:
    print(s,"不及格")

n=1
total=0
while n<=100:
    total=total+n
    n=n+1

print("1到100的总和",total)


