import numpy as np
import matplotlib.pyplot as plt
x = ['A', 'B','C', 'D']
y = [5,7,6,8]
std_devs = [0.5,1.2,0.8,1.0]
plt.bar(x,y,yerr=std_devs,capsize=5)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Error Bar plot')
plt.show()