#pgzero

import random



WIDTH = 700 # Pencerenin genişliği

HEIGHT = 700 # Pencerenin yüksekliği

score=0

TITLE = "Mezuniyet Oyunu" # Oyun penceresinin başlığı

FPS = 60# Saniyedeki Kare Sayısı

max=0

enemies=[]

bullets=[]

start_buton=Actor("start",(400,600),size=(160,110))

patlak=Actor("patlak",size=(120,120))

buton=Actor("buton",(400,600),size=(160,110))

Arkapilan=Actor("arkapilan")

oyuncu=Actor("karakter",size=(120,120))

mode = "menu"

for i in range(4):

    x = random.randint(0, 800)

    y = random.randint(-450, -50)

    enemy = Actor("enemy", (x, y),size=(100,100))

    enemy.speed = random.randint (5,10)

    enemies.append(enemy)

    

# Listeye yeni bir düşman ekleme

def new_enemy():

    x = random.randint(0, 800)

    y = -50

    enemy = Actor("enemy", (x, y),size=(100,100))

    enemy.speed = random.randint (5,16)

    enemies.append(enemy)



def draw(): # Düşmanların çizilmesi

    Arkapilan.draw()

    

    if mode=="oyun":

        oyuncu.draw()

        screen.draw.text(score, center = (720, 50), color = "white", fontsize = 78)

        screen.draw.text(max, center = (100, 50), color = "white", fontsize = 78)

        for i in range(len(enemies)):

                enemies[i].draw()

            

            # Füzelerin çizilmesi

        for i in range(len(bullets)):

                bullets[i].draw()

    elif mode== "end":

        screen.draw.text("OYUN BİTTİ!", center = (400, 400), color = "white", fontsize = 78)

        screen.draw.text(score, center = (400, 200), color = "white", fontsize = 78)

        screen.draw.text("score", center = (300, 200), color = "white", fontsize = 50)

        buton.draw()

        screen.draw.text(max, center = (600, 50), color = "white", fontsize = 78)

        screen.draw.text("en yüksek puan", center = (400, 50), color = "white", fontsize = 50)



    elif mode== 'menu':

        start_buton.draw()

    elif mode== "animation":

        screen.draw.text("CRUSH!", center = (400, 250), color = "#3c2c24", fontsize = 170)

        patlak.draw()

        

def enemy_ship():

    for i in range(len(enemies)):

        if enemies[i].y < 820:

            enemies[i].y = enemies[i].y + enemies[i].speed

        else:

            enemies.pop(i)

            new_enemy()

# Kontroller

def on_mouse_down(button,pos):

    global mode,score,enemies,enemy

    if buton.collidepoint(pos) and mode=="end":

        mode="oyun"

        score=0

        enemies=[]

        for i in range(4):

            x = random.randint(0, 800)

            y = random.randint(-450, -50)

            enemy = Actor("enemy", (x, y),size=(100,100))

            enemy.speed = random.randint (5,10)

            enemies.append(enemy)

    elif start_buton.collidepoint(pos) and mode=="menu":

        mode="oyun"

        

def mode_end():

    global mode        

    

    mode="end"

    



def on_mouse_move(pos):

    oyuncu.pos = pos



def update(dt):

    if mode=="oyun":

        enemy_ship()

        collisions()

def collisions():

    global mode

    global count

    for i in range(len(enemies)):

        if oyuncu.colliderect(enemies[i]):

            mode="animation"

            patlak.pos=oyuncu.pos

        elif mode=="animation":

            clock.schedule(mode_end, 2)            

            

            

def score_up():

    global score,max

    if mode=="oyun":

        score+=5

        if score>=max :

            max=score

        



schedule_interval(score_up,1)
