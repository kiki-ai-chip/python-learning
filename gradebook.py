import json
try:
  with open("scores.json","r",encoding="utf-8") as f:
    scores = json.load(f)
except FileNotFoundError:
   scores = {}
print("上次的成绩",scores)
for i in range(3):
 name=input("请输出科目：")
 score=int (input("请输入分数："))
 scores[name]=score

print(scores)

def average(scores):
 total=0
 for v in scores.values():
  total+=v
 return total/len(scores)

print(f"平均分:{average(scores):.2f}")

with open("scores.json","w",encoding="utf-8") as f:
 json.dump(scores,f,ensure_ascii=False,)

print("已保存到scores.json")