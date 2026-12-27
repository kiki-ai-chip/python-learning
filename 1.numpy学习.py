#一.ndarry
#1.ndarry的特性
#多维性
import numpy as np#对numpy重命名
arr= np.array(5)#创建0维的ndarry数组
print(arr)
print("arr的维度",arr.ndim)#number of  dimensions

arr= np.array([1,2,3])#创建1维的ndarry数组
print(arr)
print("arr的维度",arr.ndim)#number of  dimensions

arr= np.array([[1,2,3],[4,5,6]])#创建2维的ndarry数组
print(arr)
print("arr的维度",arr.ndim)#number of  dimensions

#同质性
arr= np.array([1,"hello"])#不同的数据类型会被强制转换成相同的数据类型
print(arr)
arr= np.array([1,2.5])#不同的数据类型会被强制转换成相同的数据类型
print(arr)

#2.ndarry的属性
arr= np.array(1)
print(arr)
print("数组的形状：",arr.shape)
print("数组的维度",arr.ndim)
print("数组元素的个数",arr.size)
print("元素的数据类型",arr.dtype)
print("元素的转置",arr.T)
arr= np.array([1,2.5,3])
print(arr)
print("数组的形状：",arr.shape)
print("数组的维度",arr.ndim)
print("数组元素的个数",arr.size)
print("元素的数据类型",arr.dtype)
print("元素的转置",arr.T)
arr= np.array([[1,2,3],[4,5,6]])
print(arr)
print("数组的形状：",arr.shape)
print("数组的维度",arr.ndim)
print("数组元素的个数",arr.size)
print("元素的数据类型",arr.dtype)
print("元素的转置",arr.T)