class Point:
    #constructor
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def draw(self):
        print("Draw")

    def move(self):
        print("Moving")


point1=Point(10,20)
print(point1.x)

point2=Point(30,40)
print(point2.x)
point1.draw()
