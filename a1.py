import pygame
import random
pygame.init()
screen=pygame.display.set_mode((400,300))
pygame.display.set_caption("Catch The Balls")
#my father told me that this is necessary because it help to ensure that the game runs smoothly with good fps and wont crash
clock=pygame.time.Clock()
basket_img=pygame.image.load("basket.png")
basket_img=pygame.transform.scale(basket_img,(80,40))
ball_img=pygame.image.load("ball.png")
ball_img=pygame.transform.scale(ball_img,(30,30))
basket_x=150
basket_y=250
basket_rect=pygame.Rect(basket_x,basket_y,80,40)
balls=[]
for i in range(7):
    ball_rect=pygame.Rect(random.randint(0,370),random.randint(-700,-50),30,30)
    balls.append(ball_rect)
score=0
font=pygame.font.Font(None,36)
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        basket_x-=5
    if keys[pygame.K_RIGHT]:
        basket_x+=5
    if basket_x<0:
        basket_x=0
    if basket_x>320:
        basket_x=320
    basket_rect.x=basket_x
    screen.fill((255,255,255))
    screen.blit(basket_img,(basket_x,basket_y))
    for ball_rect in balls:
        ball_rect.y+=5
        screen.blit(ball_img,(ball_rect.x,ball_rect.y))
        if basket_rect.colliderect(ball_rect):
            score+=1
            #move ball back to random top position
            ball_rect.x=random.randint(0,370)
            ball_rect.y=random.randint(-700,-50)
        if ball_rect.y>300:
            ball_rect.x=random.randint(0,370)
            ball_rect.y=random.randint(-700,-50)
    text=font.render("Score: "+str(score),True,(0,0,0))
    screen.blit(text,(10,10))
    if score>=7:
        win_text=font.render("YOU WIN!",True,(0,150,0))
        screen.blit(win_text,(110,140))
    pygame.display.update()
    clock.tick(30)
pygame.quit()
#I was struggling with this because I was using colliderect on the basket and ball images directly, which caused issues with collision detection and the basket and ball positions were not synced properly, so when I ran it, the scroe kept increasing because the basket and the balls spawned weirdly. Even after I made that colliderect not be on the png and instead on the rectangles, the score was still increasing weirdly because I never gave the objects proper coords so when they spawned, there was an instant overlap, makig the score increase ver quickly