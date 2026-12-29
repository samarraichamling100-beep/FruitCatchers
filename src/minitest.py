import pygame
pygame.font.init()
pygame.init()
screen = pygame.display.set_mode((800,800))

appleImg = pygame.image.load(r"ASSET\apple.png")
bananaImg = pygame.transform.scale(pygame.image.load(r"ASSET\banana.png").convert_alpha(),(75,75))
grapeImg  = pygame.transform.scale(pygame.image.load(r"ASSET\grape.png").convert_alpha(),(100,100))
appleMask = pygame.mask.from_surface(appleImg)
bananaMask = pygame.mask.from_surface(bananaImg)
grapeMask = pygame.mask.from_surface(grapeImg)
ApplePos = [200,300]
BananaPos = [100,100]
AppleMaskImg = appleMask.to_surface()
bananaMaskImg = bananaMask.to_surface()
FontTest = pygame.font.Font(r"ASSET\Fonttest-Regular.ttf",40)
FontText = FontTest.render("ABCDEFGHIJKLONPQRSTUVWXYZ",True,"WHITE","GREEN")
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        PressedKey = pygame.key.get_pressed()

        if PressedKey[pygame.K_w]:
            ApplePos[1] -= 10
        elif PressedKey[pygame.K_s]:
            ApplePos[1] += 10
        elif PressedKey[pygame.K_a]:
            ApplePos[0] -= 10
        elif PressedKey[pygame.K_d]:
            ApplePos[0] += 10

        if PressedKey[pygame.K_UP]:
            BananaPos[1] -= 10
        elif PressedKey[pygame.K_DOWN]:
            BananaPos[1] += 10
        elif PressedKey[pygame.K_RIGHT]:
            BananaPos[0] += 10
        elif PressedKey[pygame.K_LEFT]:
            BananaPos[0] -= 10

        offsetX =  ApplePos[0] - BananaPos[0]
        offsetY = BananaPos[1] - BananaPos[1]
        if(pygame.mask.Mask.overlap(appleMask,bananaMask,(offsetX,offsetY))):
            overlapPoint = pygame.mask.Mask.overlap(appleMask,bananaMask,(offsetX,offsetY))
            print(f"overlap point : {overlapPoint}")

    screen.fill("BLACK")
    screen.blit(bananaMaskImg,(BananaPos[0],BananaPos[1]))
    screen.blit(AppleMaskImg,(ApplePos[0],ApplePos[1]))
    screen.blit(FontText,(0,0))

    pygame.display.flip()
pygame.quit()