from email.utils import decode_rfc2231

scores={"语文":85,"数学":92,"英语":78}
print(scores["数学"])
scores["英语"]=80
scores["Python"]=90
print(scores["语文"],scores["Python"],scores["数学"],scores["英语"])
print("数学"in scores)
print(len(scores))
print(scores.get("物理",0))
for k,v in scores.items():
    print(k,v)


scores={"政治":64,"英语":56,"数学":80,"计算机综合":80}
for k,v in scores.items():
   print(k,v)

def average(scores):
    total=0
    for v in scores.values():
        total=total+v
    return total/len(scores)
print(average(scores))

def total(scores):
    total=0
    for v in scores.values():
        total=total+v
    return total
print(total(scores))
def report(scores):
    for k,v in scores.items():
        if(v>80):
            print(k,v,"优秀")
        elif(v>60 ):
            print(k,v,"良好")
        else:
            print(k,v,"不及格")
report(scores)



def average(scores):
    total=0
    for s in scores:
        total=total+s
    return total/len(scores)
print(average ([85, 92, 78, 90, 66]))
print(average([60, 70]))