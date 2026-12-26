import json
# 打开 scores.txt，以写的方式，utf-8 编码，起名叫 f
with open("scores.txt","w",encoding="utf-8") as f:
    f.write("语文 85\n")
    f.write("数学 85\n")
    f.write("英语 85\n")
# 以读方式打开 scores.txt，逐行读取并打印strip() 是什么：去掉字符串开头和结尾的空白（空格、\n 换行符、Tab），中间的内容不动。所以 "语文 85\n".strip() → "语文 85"。
with open("scores.txt","r",encoding="utf-8") as f:
    for line in f:
        print(line.strip())
# 试着读取一个不存在的文件；如果文件不存在就打印提示，不让程序报错崩溃
try:
    with open("no_such.txt","r",encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("文件不存在")

scores={"语文":85,"数学":92,"英语":70}#在内存里建一个字典
with open("scores.json","w",encoding="utf-8") as f:# ← 打开（不存在就新建）文件，起名叫 f
    json.dump(scores,f,ensure_ascii=False)#把字典转成 json 文字，写进 f

with open("scores.json","r",encoding="utf-8") as f:#只是把文件打开成可读，还没读内容。
    data = json.load(f)#真正执行读取，把 JSON 文字变成字典，再赋值给 data。
print(data)#打印整个字典。
print(data["英语"])#按名字取出数学的分数并打印