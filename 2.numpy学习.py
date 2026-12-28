#3.ndarray的创建
import numpy as np
#基础的创建方法
list1=[4,5,6]
arr=np.array(list1,dtype=np.float64)#命令或函数  ；列表
print(arr.ndim)#属性
print(arr)

#copy
arr1=np.copy(arr)#元素跟原始的数组相同，但不是同一个数组
print(arr1)
arr1[0]=8
arr1[1]=7
arr1[2]=6
print(arr1)
print(arr)

#预定义形状
#全0 全1 未初始化 固定值
#全0
arr=np.zeros((2,3),dtype=np.int64)#初始一个两行三列的的数组 元素全为0
print(arr)
print(arr.dtype)
arr=np.zeros((10),dtype=np.int64)
print(arr)
#全1
arr=np.ones((5,8),dtype=np.int64)#初始一个5行8列的的数组 元素全为1
print(arr)
#未初始化
arr=np.empty((2,3))
print(arr)
arr=np.empty((4,3))
print(arr)
#固定值
arr=np.full((3,4),280)
print(arr)

arr1=np.zeros_like(arr)
print(arr1)
arr1=np.empty_like(arr)
print(arr1)
arr1=np.ones_like(arr)
print(arr1)
arr1=np.full_like(arr,280)
print(arr1)

#等差数列 2 4 6 8 10
arr = np.arange(1,10,1)#start,end,step end不包含
print(arr)
arr = np.arange(2,11,2)
print(arr)
arr = np.arange(1,10,2)
print(arr)
#等间隔数列
arr=np.linspace(0,100,5,dtype=int)#间隔0-100分成4份
print(arr)
arr=np.arange(0,101,25)
print(arr)
#对数间隔数列
arr=np.logspace(0,4,3,base=2,dtype=int)
print(arr)

#特殊矩阵
#单位矩阵：主对角线的数字为1，其他为0
arr=np.eye(3,4,dtype=int) #创建一个行为N列为M的矩阵
print(arr)

#对角矩阵：主对角线上是非0的数，其他的为0
arr=np.diag([1,2,3])
print(arr)

#随机数组的生成
#生成0到1之间的随机浮点数（均匀分布）
arr=np.random.rand(2,3)
print(arr)
#生成指定范围区间的随机浮点数
arr = np.random.uniform(3,6,(2,3))
print(arr)
#生成指定范围区间的随机整数
arr = np.random.randint(3,6,(2,3))
print(arr)

#生成随机数列（正态分布）(-3,3)
arr=np.random.randn(2,3)
print(arr)

#设置随机种子
np.random.seed(20)
arr = np.random.randint(1,10,(2,5))
print(arr)