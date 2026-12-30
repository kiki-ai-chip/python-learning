"""
题目 1：温度数据分析
某城市一周的最高气温（℃）为 [28, 30, 29, 31, 32, 30, 29]。
- 计算平均气温、最高气温和最低气温。
- 找出气温超过 30℃ 的天数。
"""
import numpy as np
from debugpy.server.cli import in_range

arr=np.array([28,30,29,31,32,30,29])
print(arr)
print("平均气温是：","%.3f"%np.mean(arr))
print("最高气温是：",np.max(arr))
print("最低气温是：",np.min(arr))
day=0
for i in range(len(arr)):
    if arr[i]>30:
        day=day+1
print("超过30度的天数是",day,"天")

for i in range(len(arr)):
    if arr[i]>30:
        print("第",i+1,"天超过了30度,气温是",arr[i],"度")

"""
题目 2：学生成绩统计
某班级 5 名学生的数学成绩为 [85, 90, 78, 92, 88]。
- 计算成绩的平均分、中位数和标准差。
- 将成绩转换为十分制（假设满分为 10）。
"""
arr=np.array([85,90,78,92,88])
print("成绩的平均分是：",np.mean(arr),"分")
print("成绩的中位数是：",np.median(arr),"分")
print("标准差：%.3f"%np.std(arr))
print(arr/10)

"""
题目 3：矩阵运算
给定矩阵 A = [[1, 2], [3, 4]] 和 B = [[5, 6], [7, 8]]。
- 计算 A + B 和 A * B（逐元素乘法）。
- 计算 A 和 B 的矩阵乘法（点积）。
"""
arrA = np.array([[1, 2], [3, 4]])
arrB = np.array([[5, 6], [7, 8]])
print(arrA)
print(arrB)
print(arrA + arrB)
print(arrA * arrB)
print(arrA @ arrB)

"""题目 4：随机数据生成
生成一个 (3, 4) 的随机整数数组，范围 [0, 10)。
- 计算每列的最大值和每行的最小值。
- 将数组中的所有奇数替换为 -1。
"""
np.random.seed(0)
arr=np.random.randint(0,10,[3,4])
print(arr)
print("每列的最大值",np.max(arr,axis=0))
print("每行的最小值",np.min(arr,axis=1))
print(np.where(arr%2==1,-1,arr))
"""
题目 5：数组变形
创建一个 1 到 12 的一维数组，并转换为 (3, 4) 的二维数组。
- 计算每行的和与每列的平均值。
- 将数组展平为一维数组。
"""
arr=np.arange(1,13)
print(arr)
print(np.reshape(arr,(3,4)))
arr=np.reshape(arr,(3,4))
print("每行的和",np.sum(arr,axis=1))
print("每列的平均值",np.mean(arr,axis=0))
arr=np.reshape(arr,(12))
print(arr)

"""
题目 6：布尔索引
生成一个 (5, 5) 的随机数组，范围 [0, 20)。
- 找出数组中大于 10 的元素。
- 将所有大于 10 的元素替换为 0。
"""
np.random.seed(0)
arr=np.random.randint(0,20,(5,5))
print(arr)
print(arr[arr>10])
print(np.where(arr>10,0,arr))

"""
题目 7：统计函数应用
某公司 6 个月的销售额（万元）为 [120, 135, 110, 125, 130, 140]。
- 计算销售额的总和、均值和方差。
- 找出销售额最高的月份和最低的月份。
"""
arr=np.array([120, 135, 110, 125, 130, 140])
print("销售额的总和是",np.sum(arr))
print("销售额的均值是%.3f"%np.mean(arr))
print("销售额的方差是%.3f"%np.var(arr))
print("销售额最高的月份是",np.argmax(arr)+1)
print("销售额最低的月份是",np.argmin(arr)+1)

"""
题目 8：数组拼接
给定 A = [1, 2, 3] 和 B = [4, 5, 6]。
- 将 A 和 B 水平拼接为一个新数组。
- 将 A 和 B 垂直拼接为一个新数组。
"""
A=np.array([1, 2, 3])
B=np.array([4, 5, 6])
C=np.concatenate([A,B])
print(C)
print(np.reshape(C,(2,3)))

"""
题目 9：唯一值与排序
给定数组 [2, 1, 2, 3, 1, 4, 3]。
- 找出数组中的唯一值并排序。
- 计算每个唯一值出现的次数。
"""
arr=np.array([2, 1, 2, 3, 1, 4, 3])
print(np.unique(arr))
U_arr,counts=np.unique(arr,return_counts=True)
print(U_arr)
print(counts)
d=[]
for i in range(len(U_arr)):
    d=d+[(len(arr[arr==U_arr[i]]))]
print(d)

"""
   某商店 5 天的销售额（万元）和成本（万元）如下：
   销售额：[20, 25, 22, 30, 28]
   成本：[15, 18, 16, 22, 20]
   - 计算每天的利润（销售额 - 成本）。
   - 计算利润的平均值和标准差。
   - 找出利润最高的天数。
   """
arr1=np.array([20, 25, 22, 30, 28])
arr2=np.array([15, 18, 16, 22, 20])
print("每天的利润：",arr1-arr2)
arr3=arr1-arr2
print(np.mean(arr3))
print("%.3f"%np.std(arr3))
print(np.argmax(arr3)+1)


