import pandas as pd
import numpy as np
#常见函数
s=pd.Series([10,2,np.nan,None,3,4,5],index=['A','B','C','D','E','F','G'],name='data')
print(s)
print(s.head(3))#默认取前五行数据
print(s.tail(2))#默认取后五行数据

#查看所有的描述性信息的语句
print(s.describe())#缺失值不会统计到count里

#获取元素个数
print(s.count())#忽略缺失值

#两个获取索引
print(s.index) #通过属性
print(s.keys())  #通过方法

#判断元素是否为缺失值
print(s.isna()) #检查series里的每一个元素是否为缺失值

print(s.isin([4,5]))#检查每个元素是否在参数集合中

print(s.mean())#平均值
print(s.sum())#总和
print(s.std())#标准差
print(s.var())#方差
print(s.min())
print(s.max())
print(s.median())#中位数

print(s.sort_values())#排序
print(s.quantile(0.25))#分位数

#众数
s['H']=4
print(s.mode())
print(s.value_counts())#每个数值出现的次数

#去重操作
print(s.drop_duplicates())
print(s.unique())

print(s.nunique())#去除重复以后元素的个数
#排序 值、索引

print(s.sort_index())#按照索引排序
print(s.sort_values())#按照值排序
