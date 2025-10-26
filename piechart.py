from math import pi,sin,cos
data = [5,3,2]
labels=['A','B','C']
total = sum(data)
for i,value in enumerate(data):
    percent = value/total*100
    print(f"{labels[i]}: {' ' * int(percent/5)}{percent:.2f}%")