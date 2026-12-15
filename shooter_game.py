#Создай собственный Шутер!\
import random
from pygame import *
window = display.set_mode((700, 500))
display.set_caption('ШУТЕР')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
mixer.init()
#mixer.music.load('space.ogg')
#mixer.music.play()






class GameSprite(sprite.Sprite):
    def __init__(self, image_name, speed, rect_x, rect_y, w = 65, h = 65):
        super().__init__()
        self.image = transform.scale(image.load(image_name), (w, h))#изменение размеров
        self.speed = speed
        self.rect = self.image.get_rect()#позволяет создать прямоугольную область, засчет rect мы проверяем касание
        self.rect.x = rect_x
        self.rect.y = rect_y
        self.rect_x = rect_x
        self.rect_y = rect_y
    def resert(self):#отображение фона
        window.blit(self.image, (self.rect.x, self.rect.y))
    def start(self):
        self.rect.x = self.rect_x
        self.rect.y = self.rect_y

class Player(GameSprite):
    def __init__(self, image_name, speed, rect_x, rect_y):
        super().__init__(image_name, speed, rect_x, rect_y)
        self.score = 0 #счетчик для вылета пуль
        
    def update(self):#перемещение объекта
        keys_pressed = key.get_pressed()
        if keys_pressed[K_d] and self.rect.x < 650:
            self.rect.x += self.speed#смена положения(тоесть координата увеличивается)
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed

    def fire(self):
        self.score += 1
        key_pressed = key.get_pressed()
        if key_pressed[K_SPACE] and self.score > 30:
            self.score = 0
            bullets.add(Bullet('bullet.png', 4, self.rect.x + 24, self.rect.y, w = 20, h = 20))






class Enemy(GameSprite):
    def __init__(self, image_name, speed, rect_x, rect_y):
        super().__init__(image_name, speed, rect_x, rect_y)

    def update(self):
        global lost
        global text_lose
        if self.rect.y < 500:
            self.rect.y += self.speed
        else:
            lost +=1
            text_lose = font1.render(' Пропущено:' +str(lost), 1, (255,255, 255))
            self.rect.y = -40
            self.rect.x = random.randint(0, 650)
            self.speed = random.randint(1,3)


class Bullet(GameSprite):

    def kill(self):
        super().kill()
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < -20:
            self.kill()


        

bullets = sprite.Group()#sprite - это название модуля из пайгейма
monsters = sprite.Group()
player = Player('rocket.png', 10, 200, 400)

clock = time.Clock()#объект часы, который отслеживает время
FPS = 60
font.init()#подключение возможности использовать шрифт
font1 = font.SysFont('Arial', 32)#создание шрифта для объекта
score_fps = 0
lost = 0#счетчик для пропущенных тарелок
counter = 0#счетчик для убитых врагов
text_lose = font1.render(' Пропущено:' +str(lost), 1, (255,255, 255))#отрисовка цирфрового объекта со счетчиком  пропущенных врагов
text_win = font1.render(' Убито:' +str(counter), 1, (255,255, 255))#font1 - это шрифт, render функция создающая текст
win = font1.render('ПОБЕДА!', 1, (3, 252, 28))
lose = font1.render('ПОРАЖЕНИЕ!', 1, (252, 19, 3))
game = True
finish = False
for i in range(5):
    monsters.add(Enemy('ufo.png', random.randint(1, 3), random.randint(0, 650), -60))
while game:
    clock.tick(FPS)
    if finish != True:
        window.blit(background, (0, 0))#отображаем фон
        player.update()#update отвечает за движение player
        player.resert()
        monsters.draw(window)
        monsters.update()
        bullets.draw(window)
        bullets.update()
        player.fire()
        window.blit(text_lose, (0, 0))
        window.blit(text_win, (580, 0))
        sprites_list = sprite.groupcollide(monsters, bullets, False, True)
        if sprites_list:
            for monster in sprites_list:
                monster.rect.y = -100
                monster.rect.x = random.randint(0, 650)
            counter += 1
            text_win = font1.render(' Убито:' +str(counter), 1, (255,255, 255))
        if lost > 10:
            window.blit(lose, (300, 250))
            finish = True
        if counter > 20:
            window.blit(win, (270, 250))
            finish = True
    else:
        score_fps += 1
        if score_fps == 100:
            player.start()
            finish = False
            score_fps = 0
            counter = 0
            lost = 0
            text_lose = font1.render(' Пропущено:' +str(lost), 1, (255,255, 255))
            text_win = font1.render(' Убито:' +str(counter), 1, (255,255, 255))
            for monster in monsters:
                monster.rect.y = -90
                monster.rect.x = random.randint(0, 650)

        
        


    

    


#обработка события, клик по кнопке ("Заркыть окно")
    for e in event.get():#запуск перебора событий, которые происходят в игре
        if e.type == QUIT:#проверка крестика
            game = False   
    display.update()#показывает обновление кадров(что вообще есть на экране)