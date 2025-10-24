import pygame, sys, random   
pygame.init()
pygame.mixer.pre_init(frequency=44100,size=-16,channels=2,buffer=512)
clock = pygame.time.Clock()
text_font = pygame.font.Font("assets/04B_19.TTF",40)
game_over_font = pygame.font.Font("assets/aachenb.TTF",40)
screen = pygame.display.set_mode((888,612))
pygame.display.set_caption("Doge meme")

def create_heart():
    heart_rect_random = random.randrange(600,800)
    heart_rect = HEART.get_rect(center = (heart_rect_random,445))
    return heart_rect
def move_heart(hearts):
    for heart in hearts:
        heart.centerx -= random.choice([5,8])
    return hearts
def draw_heart(hearts):
    for heart in hearts:
        if heart.left >= 20:
            screen.blit(HEART,heart)
def collision(hearts):
    for heart in hearts:
        if dog_rect.colliderect(heart):
            over_sound.play()
            return False
    return True
def amination_dog():
    new_dog = DOG_LIST[dog_index]
    new_dog_rect = new_dog.get_rect(center = (70,dog_rect.centery))
    return new_dog, new_dog_rect
def text_display(game_state):
    if game_state == "game action":
        text_score = text_font.render("Score: " + str(int(score)),True,(0,0,0))
        score_rect = text_score.get_rect(center = (444,100))
        screen.blit(text_score,score_rect)
    elif game_state == "game over":
        #Score
        text_score = text_font.render("Score: " + str(int(score)),True,(0,0,0))
        score_rect = text_score.get_rect(center = (444,100))
        screen.blit(text_score,score_rect)
        #High score
        text_high_score = text_font.render("High score: " + str(int(high_score)),True,(0,0,0))
        high_score_rect = text_high_score.get_rect(center = (444,300))
        screen.blit(text_high_score,high_score_rect)
def update_score(score,high_score):
    if score > high_score:
        high_score = score
    return high_score

#Create avarible
dog_move = 0
gravity = 0.25
game_active = True
score = 0
high_score = 0
score_count = 200
#Background
BACKGROUND = pygame.image.load("assets/background-imac.png").convert_alpha()
#Dog
DOG_1 = pygame.image.load("assets/dog-1.png").convert_alpha()
DOG_2 = pygame.image.load("assets/dog-2.png").convert_alpha()
DOG_LIST = [DOG_1,DOG_2]
dog_index = 0
dog = DOG_LIST[dog_index]
dog_rect = dog.get_rect(center = (70,430))
#Heart
HEART = pygame.image.load("assets/heart.png").convert_alpha()
HEART_LIST = []
#Game over
GAME_OVER = game_over_font.render("Press Space key to play again!",True,(0,153,0))
GAME_OVER_RECT = GAME_OVER.get_rect(center = (444,200))
#Setup time
pygame.time.set_timer(pygame.USEREVENT,1200)
#Sound
score_sound = pygame.mixer.Sound("assets/sfx_point.wav")
# over_sound = pygame.mixer.Sound("assets/ngu-dot.wav")
over_sound = pygame.mixer.Sound("assets/that-vong.wav")
jump_sound = pygame.mixer.Sound("assets/jump.wav")

while True:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    #Background
    screen.blit(BACKGROUND,(0,0))
    if game_active:
        #Heart
        HEART_LIST = move_heart(HEART_LIST)
        draw_heart(HEART_LIST)
        #Dog
        screen.blit(dog,dog_rect)
        dog_move += gravity
        if dog_rect.bottom <= 478:
            dog_rect.centery += dog_move
            if dog_rect.bottom < 478:
                dog_index = 1
            else:
                dog_index = 0
            dog, dog_rect = amination_dog()
        #Score
        score_count -= 1
        if score_count == 0:
            score_count = 200
            score_sound.play()
        score += 0.005
        text_display("game action")
        #Collision
        game_active = collision(HEART_LIST)
    else:
        high_score = update_score(score,high_score)
        text_display("game over")
        screen.blit(GAME_OVER,GAME_OVER_RECT)
    #Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_active:
                    dog_move = -8
                    jump_sound.play()
                else:
                    game_active = True
                    HEART_LIST.clear()
                    dog_move = 0
                    dog_index = 0
                    score = 0
                    score_count = 200
                dog_rect.centery = 430
        elif event.type == pygame.USEREVENT:
            HEART_LIST.append(create_heart())
    clock.tick(120)
    pygame.display.update()