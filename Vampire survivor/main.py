from settings import *
from player import Player
from sprites import *
import random
from pytmx.util_pygame import load_pygame


class Game:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Vampire Survivor')
        self.clock = pygame.time.Clock()
        self.running = True

        # groups
        self.all_sprites = pygame.sprite.Group()
        self.collision_sprites = pygame.sprite.Group()

        self.setup()
        
        # sprites
        self.player = Player((WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2), self.all_sprites, self.collision_sprites)
        for i in range (6):
            x, y = random.randint(0, WINDOW_WIDTH), random.randint(0, WINDOW_HEIGHT)
            w, h = random.randint(60, 100), random.randint(50, 100)
            CollisionSprite((x, y), (w, h), (self.all_sprites, self.collision_sprites))

    def setup(self):
        map = load_pygame(join('Vampire survivor', 'data', 'maps', 'world.tmx'))
        print(map)

    def run(self):
        while self.running:
  
            dt = self.clock.tick() / 1000
            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.all_sprites.update(dt)
            #draw the game
            self.display_surface.fill('#3a2e4f')


            self.all_sprites.draw(self.display_surface)
            pygame.display.update()
        pygame.quit()


if __name__ == '__main__':
    game = Game()
    game.run()