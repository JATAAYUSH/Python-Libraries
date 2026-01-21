# print("Hy my name is aayush jat")
import numpy as np;

tempreatures = np.array([32.3,44.5,33.4,65.66,35.65,66])
print(np.mean(tempreatures))

#full(shape,value)
full_func = np.full(2,2)
full_func = np.full((3,5),2)
print(full_func)

#arange(start,stop,step)
print(np.arange(5,50,5))

#identity metrix
print(np.eye(3))