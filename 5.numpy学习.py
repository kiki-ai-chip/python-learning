import numpy as np
#ndarray的运算
#算数运算
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**2)
c=[1,2,3]
d=[4,5,6]
print(c+d)#两数组拼接
for i in range (len(c)):#两数组元素循环相加
    print(c[i])
    d[i]=c[i]+d[i]
print(d)

#二维运算
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
b=np.array([[4,5,6],[7,8,9],[1,2,3]])
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**2)
#二维数组与标量之间的算数运算
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a+3)
print(a-3)
print(a*3)

#广播机制1.获取形状，2.是否可以广播
#同一个维度 相同、1可以广播
a =np.array([1,2,3])#1行3列
b=np.array([[4],[5],[6]])#3行1列
print(a+b)
print(b-a)
""" a
  1 2 3
  1 2 3
  1 2 3
  
b
4 4 4
5 5 5
6 6 6
"""

#不能广播的形式
a=np.array([1,2,3])# 1*3
b=np.array([4,5]) #1*2
#行 相等 列不等 且没有一个为1

#矩阵运算
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
b=np.array([[4,5,6],[7,8,9],[1,2,3]])
print(a*b)#数组对应元素相乘
print(a@b)#矩阵相乘
