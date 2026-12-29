#列求和 行求和 转置 拉平
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.sum(arr))
print(np.sum(arr,axis=0))#列求和
print(np.sum(arr,axis=1))#行求和
print(np.mean(arr,axis=0))#列求平均
print(np.mean(arr,axis=1))#行求平均
print(arr.T)
print(np.transpose(arr))
print(np.reshape(arr,(3,2)))
