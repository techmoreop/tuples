p = (1,0,0,0,1,1,0) 
rainy = 0
sunny = 0
for i in range(0,7):
        if p[i] != 1:
            rainy += 1
        else:
            sunny += 1
print(p)
print(rainy)
print(sunny)