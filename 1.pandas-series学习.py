#series的创建
import pandas as pd
s =pd.Series([1,2,3,4,5,])
print(s)
#自定义索引
s=pd.Series([1,2,3,4,5],index=['A','B','C','D','E'])
print(s)
s=pd.Series([1,2,3,4,5],index=[1,2,3,4,5])
print(s)
#定义标签name
s=pd.Series([1,2,3,4,5],index=[1,2,3,4,5],name="月份")
print(s)
#通过字典方式创建
s=pd.Series({"a":1,"b":2,"c":3,"d":4,"e":5})
print(s)
s1=pd.Series(s,index=['a','b'])
print(s1)
s=pd.Series([1,2,3,4,5],index=[1,2,3,4,5],name="月份")
s2=pd.Series(s,index=[1,2])
print(s2)


#Series的属性
'''
index:Series的索引对象
values：Series的值
dtype或dtypes：Series的元素类型
shape:Series的形状
ndim：Series的维度
size：Series的元素个数
name：Series的名称
loc[]显示索引，按标签索引或切片
iloc[]隐式索引，按位置索引或切片
at[]使用标签访问单个元素
iat[]使用位置访问单个元素
'''
s=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'],name='test')
print(s)
print(s.index)
print(s.values)
print(s.shape,s.ndim,s.size)
print(s.dtype,s.name)
print(s.loc['a'])#显示索引
print(s.loc['a':'d'])
print(s.iloc[0])#隐式索引
print(s.iloc[0:0])
print(s.at['a'])
print(s.iat[2])#at和iat不支持切片


#Series访问数据
print(s["a"])
print(s[s<3])#布尔索引
s["f"]=6
print(s.head(2))#head默认查看前5行数据
print(s.tail(1))#tail默认查看后5行数据
