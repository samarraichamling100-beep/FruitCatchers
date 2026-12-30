import pygame,os,random
pygame.mixer.init()
pygame.init()
screenwidth = 500
screenheight = 500
fps = 60
clock = pygame.time.Clock()
screen = pygame.display.set_mode((screenwidth,screenheight))
pygame.mixer.music.load(r"ASSET\coin collecting sound.mp3")
print(f"Current filepath : {os.getcwd()}")
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
BLACK = (0,0,0)
WHITE = (255,255,255)
class STYLE:
    def __init__(self):
        self.fonttype      = pygame.font.SysFont("Arial",30)
        self.background_img = pygame.image.load(r"ASSET\background.png")
        self.lifeImg        = pygame.image.load(r"ASSET\life.png")
        self.lifes = 3
        self.gameover       = False
        self.gameoverMessage = self.fonttype.render("Game Over",True,RED,None)
        self.RestartMenu     = self.fonttype.render("Press R to restart",True,GREEN,None)

    def draw_gameover(self,score):
        self.ScoreMessage = self.fonttype.render(f"You achieved : {score} Score",True,BLUE)
        screen.blit(self.gameoverMessage,(150,150))
        screen.blit(self.ScoreMessage,(150,200))
        screen.blit(self.RestartMenu,(150,300))
    def draw_score(self,score):
        self.ScoreMessage = self.fonttype.render(f"Score : {score}",True,BLUE)
        screen.blit(self.ScoreMessage,(350,20))    
    def draw_background(self):
        screen.blit(self.background_img,(0,0))
    def draw_UI(self,score):
        for i in range(self.lifes):
            screen.blit(self.lifeImg,(i * 40,20))
        self.draw_score(score)
    def check_gameover(self):
        if self.lifes <= 0:
            self.gameover = True
class FRUIT:
    def __init__(self):

        self.fruits = ["apple","banana","grape"]
        self.appleImg = pygame.image.load(r"ASSET\apple.png")
        self.bananaImg = pygame.transform.scale(pygame.image.load(r"ASSET\banana.png"),(75,75))
        self.grapeImg  = pygame.transform.scale(pygame.image.load(r"ASSET\grape.png"),(100,100))
        self.appleMask = pygame.mask.from_surface(self.appleImg)
        self.bananaMask = pygame.mask.from_surface(self.bananaImg)
        self.grapeMask = pygame.mask.from_surface(self.grapeImg)
        self.appleRect = self.appleImg.get_rect()
        self.bananaRect = self.bananaImg.get_rect()
        self.grapeRect  = self.grapeImg.get_rect()
        self.CurrentFruitRect = pygame.Rect(0,100,0,0)
        self.CurrentFruitMask = pygame.mask.Mask((0,0),False)
        self.randomfruit = ""
        self.gravity  = 3
        self.remove_life = False
        self.randomfruit,self.CurrentFruitRect.x,self.CurrentFruitRect.y = self.choose_random_fruit(self.fruits)
    @staticmethod
    def choose_random_fruit(fruits):
        #print("collision detected")
        print("choosing random fruit")
        randomfruit = random.choice(fruits)
        CurrentFruitRectX,CurrentFruitRectY = random.randint(0,screenwidth - 50),random.randint(0,100)
        return randomfruit,CurrentFruitRectX,CurrentFruitRectY 
    def draw_fruit(self):
        if(self.randomfruit == "apple"):
            self.CurrentFruitMask = self.appleMask
            screen.blit(self.appleImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
        elif(self.randomfruit == "banana"):
            screen.blit(self.bananaImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
            self.CurrentFruitMask = self.bananaMask
        elif(self.randomfruit == "grape"):
            screen.blit(self.grapeImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
            self.CurrentFruitMask = self.grapeMask

    def move_fruit(self):
        self.CurrentFruitRect.y += self.gravity
        if(self.CurrentFruitRect.y > screenheight):
            #print("fruit y collision detected")
            self.randomfruit,self.CurrentFruitRect.x,self.CurrentFruitRect.y = self.choose_random_fruit(self.fruits)
            self.remove_life = True
class BASKET:
    def __init__(self):
        self.score = 0
        self.basketImg = pygame.image.load(r"ASSET\basket.png")
        self.basketRect = self.basketImg.get_rect(x=275,y=375)
        self.basketMask = pygame.mask.from_surface(self.basketImg)
        self.MousePos   = pygame.math.Vector2()
    def draw_basket(self):
        screen.blit(self.basketImg,self.basketRect)
    def move_basket(self):
        self.basketRect.x,self.basketRect.y = pygame.mouse.get_pos()
        if(self.basketRect.y <= 300):
            self.basketRect.y = 300
        elif(self.basketRect.y >= screenheight - self.basketRect.height):
            self.basketRect.y = screenheight - self.basketRect.height
        if(self.basketRect.x >= screenwidth - self.basketRect.width):
            self.basketRect.x = screenwidth - self.basketRect.width
        elif(self.basketRect.x <= 0):
            self.basketRect.x = 0
    def check_basket_collision(self,fruitmask,fruitrect):

        if pygame.mask.Mask.overlap(self.basketMask,
                                         fruitmask,
                                         (fruitrect.x - self.basketRect.x,
                                          fruitrect.y - self.basketRect.y)
                                          ):
            self.score += 1
            return True
            
class MAIN ():
    def __init__(self):
        self.fruit = FRUIT()
        self.style = STYLE()
        self.basket = BASKET()
    def restart(self):
        self.fruit = FRUIT()
        self.style = STYLE()
        self.basket = BASKET()
    def draw_elements(self):
        screen.fill(BLACK)
        if(self.style.gameover):
            self.style.draw_gameover(self.basket.score)
        else:
            self.style.draw_background()
            self.style.draw_UI(self.basket.score)
            self.fruit.draw_fruit()
            self.basket.draw_basket()
    def move_elements(self):
        if self.style.gameover:
            pass
        else:
            self.fruit.move_fruit()
            self.basket.move_basket()
    def check_collision(self):
        self.style.check_gameover()
        if self.style.gameover:
            return
        if self.basket.check_basket_collision(self.fruit.CurrentFruitMask,self.fruit.CurrentFruitRect):
            pygame.mixer.music.play()
            self.fruit.randomfruit,self.fruit.CurrentFruitRect.x,self.fruit.CurrentFruitRect.y = self.fruit.choose_random_fruit(self.fruit.fruits)
        if self.fruit.remove_life:
            self.style.lifes -= 1
            self.fruit.remove_life = False


main = MAIN()
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            main.restart()
    main.draw_elements()
    main.move_elements()
    main.check_collision()
    pygame.display.flip()
pygame.quit()