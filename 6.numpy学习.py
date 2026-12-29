 #numpy中常用函数
 #1.基本数学函数
 #计算平方根
import numpy as np
print(np.sqrt(9))#计算9的平方根
print(np.sqrt([1,4,9]))
arr =np.array([1,25,81])
print(np.sqrt(arr))

#计算指数e^x
print(np.exp(1))#计算e的多少次方
print(np.exp(0))

#计算自然对数 lnx
print(np.log(2.71))

#计算三角函数 正弦值 余弦值

print(np.sin(1))
print(np.sin(-1))
print(np.sin(np.pi))
print(np.cos(np.pi))
print(np.sin(np.pi/2))
print(np.cos(np.pi/2))

#计算绝对值
arr=np.array([-1,1,2,-3])
print(np.abs(arr))

#计算a的b次幂
print(np.power(arr,3))

#四舍五入和ieee754 标准四舍五入类似 一般保留偶数
print(np.round([3.2,4.5,5.5,9.6]))

#向上取整 向下取整
arr=np.array([1.6,25.1,81.7])
print(np.ceil(arr))#向上取
print(np.floor(arr))#向下

#检测缺失值NaN
print(np.isnan([1,2,np.nan,3]))

#2.统计函数 求和、计算平均值、计算中位数、标准差、方差、查找最大值、查找最小值、计算分位数、累积和、累积差

arr=np.random.randint(1,50,8)
print(arr)

#求和
print(np.sum(arr))
print(np.sum([1,2,3]))

#计算平均数
print(np.mean(arr))
print(np.mean([1,2,3]))

#计算中位数 奇数个数：排序后中间的数 偶数个数：中间两个数的平均值
print(np.median(arr))
print(np.median([1,3,4]))
print(np.median([1,2,3,4]))

#计算标准差和方差
print(np.var([1,2,3]))#(1-2)^2+(2-2)^2+(3-2)^2 /3
print(np.std([1,2,3]))#方差开根号
print(np.var(arr))
print(np.std(arr))
arr1=np.array([1,2,1,2,1,1,1,2])
arr2=np.array([1,0,3,0,0,0,4,3])
print(np.mean(arr1))
print(np.mean(arr2))
print(np.var(arr1))
print(np.var(arr2))

#计算最大值、最小值
print(arr)
print(np.max(arr),np.argmax(arr))
print(np.min(arr),np.argmin(arr))

#分位数
#中位数
print(np.median([1,2,3]))
print(np.median([1,2,3,4]))
np.random.seed(0)
arr=np.random.randint(0,100,4)
print(arr)
print(np.median(arr))
print(np.percentile(arr,100))

#累积和 累积积

arr = np.array([1,2,3])
print(np.sum(arr))
print(np.cumsum(arr))
print(np.cumprod(arr))

#比较函数
#比较是否大于、小于、等于
#逻辑与、或、非
#检查数组中是否有一个true，是否所有的都为True，自定义条件

#是否大于
print(np.greater([3,4,5,6,7],4))
#是否小于
print(np.less([3,4,5,6,7],4))
#是否等于
print(np.equal([3,4,5,6,7],4))
print(np.equal([3,4,5],[4,4,4]))

#与
print(np.logical_and([1,0],[1,1]))
print(np.logical_or([1,0],[0,0]))
print(np.logical_not([1,0]))

#检查元素 是否有一个元素为True
print(np.any([0,0,0,0,1]))
print(np.any([0,0,0,0,0]))
#检查元素 是否全部元素为True
print(np.all([0,0,0,1]))
print(np.all([1,1,1,1]))

#自定义条件
#print(np.where(条件，符合，不符合))
arr = np.array([1,2,3,4,5])
print(np.where(arr>3,arr,0))
print(np.where(arr<3,arr,0))

#奇偶
arr=np.array([1,2,3,4,5])
print(np.where(arr%2==0,arr,0))
print(np.where(arr%2==1,arr,0))

score=np.random.randint(50,100,20)
print(score)
print(np.where(score>=60,"及格","不及格"))
#嵌套
print(np.where(
    score<60,"不及格",np.where(score<80,"良好","优秀")
))
#np.select
print(np.select([score>80,(score>=60)&(score<=80),score<60],["优秀","良好","不及格"],default="未知"))
#排序函数
np.random.seed(0)
arr=np.random.randint(1,100,20)
print(arr)
#print(arr.sort())
#print(arr)
print(np.sort(arr))
print(np.argsort(arr))
print(arr)

#去重
print(np.unique(arr))

#两数组拼接
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
print(arr1+arr2)
print(np.add(arr1,arr2))
print(np.concatenate([arr1,arr2]))

#数组的分割
print(np.split(arr,5))
print(np.split(arr,[6,12,18]))

#调整数组形状
print(np.reshape(arr,[4,5]))
print(np.reshape(arr,[2,10]))
