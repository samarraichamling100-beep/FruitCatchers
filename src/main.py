import pygame,os,random
pygame.init()
screenwidth = 500
screenheight = 500
fps = 100
clock = pygame.time.Clock()
screen = pygame.display.set_mode((screenwidth,screenheight))

print(f"Current filepath : {os.getcwd()}")
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
class STYLE:
    def __init__(self):
        self.background_img = pygame.image.load(r"ASSET\background.png")
        self.lifeImg        = pygame.image.load(r"ASSET\life.png")
        self.lifes = 3

    def draw_UI(self):
        for i in range(self.lifes):
            screen.blit(self.lifeImg,(i * 40,20))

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
        self.CurrentFruitRect = pygame.Rect(0,0,0,0)
        self.CurrentFruitMask = pygame.mask.Mask((0,0),False)
        self.randomfruit = ""
        self.gravity  = 6
        self.remove_life = False
        self.choose_random_fruit(self.fruits)
    @staticmethod
    def choose_random_fruit(fruits):
        print("collision detected")
        randomfruit = random.choice(fruits)
        CurrentFruitRectX,CurrentFruitRectY = random.randint(0,screenwidth - 50),random.randint(0,100)
        return randomfruit,CurrentFruitRectX,CurrentFruitRectY 
    def draw_apple(self):
        if(self.randomfruit == "apple"):
            self.CurrentFruitMask = self.appleMask
            screen.blit(self.appleImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
        elif(self.randomfruit == "banana"):
            screen.blit(self.bananaImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
            self.CurrentFruitMask = self.bananaMask
        elif(self.randomfruit == "grape"):
            screen.blit(self.grapeImg,(self.CurrentFruitRect.x,self.CurrentFruitRect.y))
            self.CurrentFruitMask = self.grapeMask

    def move_apple(self):
        self.CurrentFruitRect.y += self.gravity
        if(self.CurrentFruitRect.y > screenheight):
            print("fruit y collision detected")
            self.randomfruit,self.CurrentFruitRect.x,self.CurrentFruitRect.y = self.choose_random_fruit(self.fruits)
            self.remove_life = True
class BASKET:
    def __init__(self):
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
            return True
            

style = STYLE()
fruit = FRUIT()
basket = BASKET()
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif basket.check_basket_collision(fruit.CurrentFruitMask,fruit.CurrentFruitRect):
            fruit.randomfruit,fruit.CurrentFruitRect.x,fruit.CurrentFruitRect.y = fruit.choose_random_fruit(fruit.fruits)
    if fruit.remove_life:
        print("removing life")
        style.lifes -= 1
        fruit.remove_life = False
    screen.fill((0,0,0))
    screen.blit(style.background_img,(0,0))
    clock.tick(fps)
    fruit.draw_apple()
    style.draw_UI()
    fruit.move_apple()
    basket.draw_basket()
    basket.move_basket()
    pygame.display.flip()
pygame.quit()