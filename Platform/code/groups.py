from settings import *

class AllSprite(pygame.sprite.Group):
    # The camera
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface() # get the display surface
        self.offset = pygame.Vector2() # offset to add to camera
        self.level_width = WINDOW_WIDTH
        self.level_height = WINDOW_HEIGHT

    def draw(self, target_pos):
        ''' Offset the whole map according to target_pos '''
        # center the camera on the target
        self.offset.x = -(target_pos[0] - WINDOW_WIDTH / 2)
        self.offset.y = -(target_pos[1] - WINDOW_HEIGHT / 2)

        # clamp the camera at the level edges
        self.offset.x = max(-(self.level_width - WINDOW_WIDTH), min(0, self.offset.x))
        self.offset.y = max(-(self.level_height - WINDOW_HEIGHT), min(0, self.offset.y))

        for sprite in self:
            # drawing new sprites with offset each update
            self.display_surface.blit(sprite.image, sprite.rect.topleft + self.offset)