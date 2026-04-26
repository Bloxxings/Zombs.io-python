import pygame
from assets import assets

class App:
    def __init__(self):
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.clock = pygame.time.Clock()
        self.running = True
        self.x = 0
        self.y = 0
        self.TILE_SIZE = 48
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = self.screen.get_size()
        self.map_grass = assets.map.grass
        
        # Font for UI
        pygame.font.init()
        self.font = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)
        self.font_large = pygame.font.Font(None, 32)
        
        # Player resources
        self.wood = 32
        self.gold = 0
        self.stone = 42
        self.tokens = 0
        self.wave = '-'
        self.health = 100
        self.max_health = 100
        
        # UI settings
        self.ui_scale = 1.0

    
    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    self.running = False
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 4 and self.TILE_SIZE < 48: # Scroll up
                        self.TILE_SIZE += 8
                        self.map_grass = pygame.transform.scale(self.map_grass, (self.TILE_SIZE, self.TILE_SIZE))
                    elif event.button == 5 and self.TILE_SIZE > 8: # Scroll down
                        self.TILE_SIZE -= 8
                        self.map_grass = pygame.transform.scale(self.map_grass, (self.TILE_SIZE, self.TILE_SIZE))

            
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.y -= 5
        if keys[pygame.K_DOWN]:
            self.y += 5
        if keys[pygame.K_LEFT]:
            self.x -= 5
        if keys[pygame.K_RIGHT]:
            self.x += 5

    def draw(self):
        self.screen.fill((0, 0, 0))
        # Draw open world 
        self.draw_map()
        # Draw player
        # Draw zombies
        # Draw items
        # Draw UI

    def draw_map(self):
        startScreenX = int(self.x // self.TILE_SIZE)
        startScreenY = int(self.y // self.TILE_SIZE)
        endScreenX = int((self.x + self.SCREEN_WIDTH) // self.TILE_SIZE) + 2
        endScreenY = int((self.y + self.SCREEN_HEIGHT) // self.TILE_SIZE) + 3

        mousePosition = pygame.mouse.get_pos()
        mouseTileX = (self.x + mousePosition[0]) // self.TILE_SIZE
        mouseTileY = (self.y + mousePosition[1]) // self.TILE_SIZE

        for tileY in range(startScreenY, endScreenY):
            for tileX in range(startScreenX, endScreenX):
                drawX = tileX * self.TILE_SIZE - self.x
                drawY = tileY * self.TILE_SIZE - self.y

                self.screen.blit(self.map_grass, (drawX, drawY))

if __name__ == "__main__":
    app = App()
    app.run()
    pygame.quit()