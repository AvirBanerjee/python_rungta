class Math:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self, other):
        return Math(self.x +other.x, self.y +other.y) 
    def __sub__(self, other):
        return Math(self.x -other.x, self.y -other.y)  
    def __floordiv__(self, other):
        return Math(self.x // other.x, self.y //other.y)
    def __str__(self):
        return f"{self.x} {self.y}"
    
m=Math(5,6)
p=Math(7,8)

q=m+p #Math.__add__(m,p)
s=m-p
d=m//p

print(q,s,d)