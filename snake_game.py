import turtle
import time
import random
import winsound
import threading

def play_background_music():
    while True:
        winsound.Beep(440, 500)  # 播放一个简单的音效
        time.sleep(0.5)

# 在后台线程中播放音乐
music_thread = threading.Thread(target=play_background_music, daemon=True)
music_thread.start()

# 设置窗口
screen = turtle.Screen()
screen.title("贪吃蛇游戏")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# 创建蛇头
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("white")
head.penup()
head.goto(0, 0)
head.direction = "Stop"

# 创建食物
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# 蛇身体段列表
segments = []

# 分数
score = 0
high_score = 0

# 显示分数
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write(f"分数: {score} 最高分: {high_score}", align="center", font=("微软雅黑", 24, "normal"))

# 方向控制函数
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# 键盘绑定
screen.listen()
screen.onkey(go_up, "w")
screen.onkey(go_down, "s")
screen.onkey(go_left, "a")
screen.onkey(go_right, "d")

# 主游戏循环
while True:
    screen.update()

    # 检查是否撞到边界
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        # 播放游戏结束音效
        winsound.Beep(200, 500)  # 低音调的音效表示游戏结束
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "Stop"
        
        # 隐藏蛇身
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        
        # 重置分数
        score = 0
        pen.clear()
        pen.write(f"分数: {score} 最高分: {high_score}", align="center", font=("微软雅黑", 24, "normal"))

    # 检查是否吃到食物
    if head.distance(food) < 20:
        # 播放吃到食物的音效
        winsound.Beep(880, 100)  # 更高音调的短暂音效
        
        # 在随机位置生成新的食物
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # 添加新的身体段
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

        # 增加分数
        score += 10
        if score > high_score:
            high_score = score
        pen.clear()
        pen.write(f"分数: {score} 最高分: {high_score}", align="center", font=("微软雅黑", 24, "normal"))

    # 移动蛇身
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # 如果有身体段，移动第一段到蛇头位置
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # 检查是否撞到自己
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "Stop"

            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()

            score = 0
            pen.clear()
            pen.write(f"分数: {score} 最高分: {high_score}", align="center", font=("微软雅黑", 24, "normal"))

    time.sleep(0.1)  # 控制游戏速度
