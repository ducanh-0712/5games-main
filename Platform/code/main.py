from settings import * 
from sprites import *
from groups import AllSprite
from pytmx.util_pygame import load_pygame

class Game:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Platformer')
        self.clock = pygame.time.Clock()
        self.running = True

        # groups 
        self.all_sprites = AllSprite()
        self.collision_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()

        self.load_assets()
        self.setup()

    def load_assets(self):
        self.player_frames = import_folder('images', 'player')

        self.bullet_surf = pygame.image.load(path('images', 'gun', 'bullet.png')).convert_alpha()
        self.fire_surf = pygame.image.load(path('images', 'gun', 'fire.png')).convert_alpha()

        self.shoot_sound = pygame.mixer.Sound(path('audio', 'shoot.wav'))
        self.shoot_sound.set_volume(0.2)

    def setup(self):
        ''' Setup everything in the game '''
        tmx_map = load_pygame(path('data', 'maps', 'world.tmx'))
        # print([layer.name for layer in tmx_map.layers]) --> ['Main', 'Decoration', 'Entities']
        tile = tmx_map.tilewidth
        self.level_width = tmx_map.width * tile
        self.level_height = tmx_map.height * tile
        self.all_sprites.level_width = self.level_width
        self.all_sprites.level_height = self.level_height

        for x, y, image in tmx_map.get_layer_by_name('Main').tiles(): #.tiles() gives grid pos (x, y) and its image
            Sprite((x * tile, y * tile), image, (self.all_sprites, self.collision_sprites))
            # multiply grid pos to tile size to get pixel pos

        for x, y, image in tmx_map.get_layer_by_name('Decoration').tiles():
            Sprite((x * tile, y * tile), image, self.all_sprites)

        # create player from the Entities object layer
        for obj in tmx_map.get_layer_by_name('Entities'):
            if obj.name == 'Player':
                self.player = Player((obj.x, obj.y), self.all_sprites, self.collision_sprites, self.player_frames, self.create_bullet)

    def create_bullet(self, pos, direction):
        x = pos[0] + direction * 34
        Bullet(self.bullet_surf, (x, pos[1]), direction, (self.all_sprites, self.bullet_sprites))
        Fire(self.fire_surf, self.all_sprites, self.player)
        self.shoot_sound.play()

    def run(self):
        while self.running:
            dt = min(self.clock.tick() / 1000, 0.05)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False 
            
            # update
            self.all_sprites.update(dt)

            # draw 
            self.display_surface.fill(BG_COLOR)
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()
        
        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run() 