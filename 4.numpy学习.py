import numpy as np
#5.索引与切片

#一维数组的索引与切片
arr=np.random.randint(1,100,20)
print(arr)
print(arr[0])
print(arr[:])#获取全部的数据
print(arr[2:9])#左闭右开 start：end+1
print(arr[slice(2,15,3)])#左闭右开 start,end,step
print(arr[(arr>20) & (arr<80)])#布尔索引

#二维数组的索引与切片
arr=np.random.randint(1,100,(4,8))
print(arr)
print(arr[1,5])
print(arr[:,:])
print(arr[0,:])
print(arr[0,2:5])
print(arr[:,2])
print(arr[arr>50])
print(arr[2,:])
print(arr[2][arr[2]>50])
print(arr[:,3][arr[:,3]>50])


