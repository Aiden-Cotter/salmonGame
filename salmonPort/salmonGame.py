from cmu_graphics import *
from cmu_graphics import cmu_graphics
body = Group(Circle(200,200,7.5,fill='salmon'),Circle(200,200,4,fill='white'),Circle(200,200,2,fill='black'))
tail = Polygon(195,200,185,195,185,205,fill='salmon')
salmon = Group(body,tail)
app.ground=Group(Rect(0,380,100,20),Rect(170,380,230,20),Rect(0,0,10,300),Rect(0,350,10,50),Rect(380,0,20,340),Rect(0,340,170,10),Rect(240,235,20,115),Rect(100,300,160,10),Label("Arrow keys to move",200,20,size=15),Label("Down to slide/slam",200,40,size=15),Label("r to reset",200,60,size=15),Label("s to skip",200,80,size=15),Label("Green is bouncy",200,100,size=15),Label("Orange is speedy",200,120,size=15),Label("Blue is the goal",200,140,size=15),Label("How fast can you go?",200,160,size=15),Label("(Jump into walls",330,20),Label("to slide up them!)",330,40))
app.xSpring=Group(Rect(240,340,20,40,fill='limeGreen'),Rect(0,300,10,40,fill='limeGreen'))
app.boost=Group(Rect(280,360,30,20,fill='orange'))
app.goal=Group(Rect(380,340,20,40,fill='lightBlue'))
time = Label("0 Frames", 50,25)
level = Label("Level 1", 50,40)
lastTime = Label("Last time: N/A",50,55)
app.levelTimes = []
app.totalTime = 0
app.level = 1
app.trueTime=0
music = Sound('salmon.mp3')
music.play(loop=True)
def salmonReset():
    if app.level==1:
        app.trueTime=0
    app.timer=0
    body.width=15
    body.height=15
    tail.x1, tail.x2, tail.x3 = body.centerX-5, body.centerX-15,body.centerX-15
    salmon.dx = 0
    salmon.dy = 0
    salmon.direction = 1
    salmon.slide = -1
    salmon.slam = 0
    salmon.centerX = 30
    salmon.centerY = 370
    app.ticking = False
salmonReset()
def nextLevel(inputLevel):
    if inputLevel != 6:
        app.level += 1
        salmonReset()
        app.ground.clear()
        app.xSpring.clear()
        app.boost.clear()
        app.goal.clear()
        if inputLevel == 1:
            app.ground=Group(Rect(0,380,100,20),Rect(160,380,100,20),Rect(290,380,80,20),Rect(160,350,30,10),Rect(290,310,20,20),Rect(55,325,30,10),Rect(270,310,40,10),Rect(0,0,10,400),Rect(390,0,10,400))
            app.xSpring=Group(Rect(290,330,20,50,fill='limeGreen'))
            app.boost=Group(Rect(70,280,50,10,fill='orange'))
            app.goal=Group(Rect(370,380,20,20,fill='lightBlue'))
        elif inputLevel == 2:
            app.ground=Group(Rect(0,380,400,20),Rect(0,0,10,400),Rect(390,0,10,400),Rect(10,340,230,10),Rect(70,300,250,10),Rect(110,220,210,10),Rect(10,260,210,10))
            app.xSpring=Group(Rect(300,310,20,70,fill='limeGreen'),Rect(10,210,10,130,fill='limeGreen'),Rect(300,230,20,70,fill='limeGreen'))
            app.boost=Group(Rect(70,290,20,10,fill='orange'))
            app.goal=Group(Rect(320,360,70,20,fill='lightBlue'))
        elif inputLevel == 3:
            app.ground=Group(Rect(0,380,400,20),Rect(0,0,10,400),Rect(390,0,10,400),Rect(80,330,40,50),Rect(180,280,40,100),Rect(280,230,40,160),Rect(220,330,60,50))
            app.boost=Group(Rect(80,320,20,10,fill='orange'),Rect(180,270,20,10,fill='orange'),Rect(280,220,20,10,fill='orange'))
            app.goal=Group(Rect(320,360,70,20,fill='lightBlue'))
        elif inputLevel == 4:
            app.ground=Group(Rect(0,380,110,20),Rect(0,0,10,400),Rect(390,0,10,400),Rect(210,380,100,20),Rect(230,340,40,10),Rect(90,305,60,10),Rect(90,270,80,10),Rect(260,235,100,10),Rect(360,175,10,70))
            app.xSpring=Group(Rect(340,340,20,40,fill='limeGreen'),Rect(20,250,10,30,fill='limeGreen'))
            app.boost=Group(Rect(110,295,20,10,fill='orange'))
            app.goal=Group(Rect(260,165,110,10,fill='lightBlue'))
        elif inputLevel == 5:
            app.ground=Group(Rect(0,380,400,20),Rect(0,0,10,400),Rect(390,0,10,400),Label("Times: "+str(app.levelTimes)+" Total time: "+str(app.totalTime),200,200,size=15),Label("True time: "+str(app.trueTime),200,220,size=15),Label("Music and programming by me",200,240,size=15),Label("No AI was used in the making of this project",200,260,size=15))
        level.value = "Level "+str(app.level)
def onKeyHold(keys):
    if keys != ['r'] and keys != ['s'] and keys != ['r','s']:
        app.ticking = True
    if 'left' in keys and salmon.slide < 1:
        tail.x1, tail.x2, tail.x3 = body.centerX+5, body.centerX+15,body.centerX+15
        if salmon.dx > -3:
            salmon.dx -= 1
        else:
            salmon.dx -= 0.5
        salmon.direction = -1
    if 'right' in keys and salmon.slide < 1:
        tail.x1, tail.x2, tail.x3 = body.centerX-5, body.centerX-15,body.centerX-15
        if salmon.dx < 3:
            salmon.dx += 1
        else:
            salmon.dx += 0.5
        salmon.direction = 1
def onKeyPress(key):
    app.ticking = True
    if key == 'up' and salmon.slide < 10:
        if app.ground.hits(body.centerX,body.bottom):
            salmon.dy = -6
    if key == 'down' and salmon.slide == -1:
        if app.ground.hits(body.centerX,body.bottom):
            salmon.slide = 25
            salmon.height = 17
            salmon.centerY -= 1
            salmon.dx = 0
        elif not app.ground.hitsShape(body):
            salmon.slam = 1
    if key == 'r':
        salmonReset()
    if key == 's':
        app.levelTimes.append('N/A')
        nextLevel(app.level)
def onStep():
    time.value = str(app.timer)+" Frames"
    if app.goal.hitsShape(salmon):
        app.ticking = False
        lastTime.value = "Last time: " + str(app.timer)
        app.levelTimes.append(str(app.timer))
        app.totalTime+=app.timer
        nextLevel(app.level)
    if app.ticking == True:
        app.timer += 1
        app.trueTime += 1
    if salmon.slam == 0:
        tail.y1,tail.y2,tail.y3=body.centerY,body.centerY-5,body.centerY+5
        body.width = 15
        if app.boost.hitsShape(body):
            salmon.dx=9*salmon.direction
        if salmon.dx > 9:
            salmon.dx = 9
        elif salmon.dx < -9:
            salmon.dx = -9
        salmon.centerX += salmon.dx
        salmon.centerY -= 1
        if app.ground.hits(body.left,body.centerY) or app.ground.hits(body.right,body.centerY):
            while app.ground.hits(body.left,body.centerY) or app.ground.hits(body.right,body.centerY):
                try:
                    salmon.centerX -= salmon.dx/abs(salmon.dx)
                except:
                    pass
            salmon.dx = 0
            salmon.slide = 0
        if app.xSpring.hitsShape(body):
            salmon.dx += 1.5*salmon.dx/abs(salmon.dx)
            salmon.dx = -1*salmon.dx
            salmon.centerX += salmon.dx
        salmon.centerY += 1
        if salmon.slide > 15 or (salmon.slide < 15 and salmon.slide > 0):
            salmon.slide -= 1
        elif salmon.slide == 15:
            salmon.height = 10
            salmon.centerY += 3.5
            salmon.dx = 6*salmon.direction
            salmon.slide -= 1
        else:
            if salmon.slide == 0:
                salmon.slide = -1
                salmon.height = 15
                salmon.centerY -= 2.5
            if salmon.dx < 0:
                salmon.dx += 0.5
            elif salmon.dx > 0:
                salmon.dx -= 0.5
            salmon.centerY += salmon.dy
            if salmon.dy >= 0:
                if app.ground.hitsShape(body):
                    while app.ground.hitsShape(body):
                        salmon.centerY -= 1
                    salmon.centerY += 1
                    salmon.dy = 0
                elif salmon.dy < 9:
                    salmon.dy += 0.5
            else:
                if app.ground.hits(body.centerX,body.top):
                    while app.ground.hits(body.centerX,body.top):
                        salmon.centerY += 1
                        salmon.dy = 0
                elif salmon.dy < 9:
                    salmon.dy += 0.5
    else:
        salmon.centerY += 9
        body.width = 10
        tail.y1,tail.y2,tail.y3=body.centerY-7.5,body.centerY-17.5,body.centerY-17.5
        tail.x1,tail.x2,tail.x3=body.centerX,body.centerX-4,body.centerX+4
        if app.ground.hitsShape(body):
            salmon.slam = 0
            if salmon.direction == -1:
                tail.x1, tail.x2, tail.x3 = body.centerX+5, body.centerX+15,body.centerX+15
            elif salmon.direction == 1:
                tail.x1, tail.x2, tail.x3 = body.centerX-5, body.centerX-15,body.centerX-15
            while app.ground.hitsShape(body):
                salmon.centerY -= 1
            salmon.dx = 0
            salmon.dy = 0
cmu_graphics.run()
#Total time world record: 622
#True time world record: 646