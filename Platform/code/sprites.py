from settings import *


# Drawing the Level onscreen
class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(topleft = pos)

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, collision_sprites, frames, create_bullet):
        super().__init__(groups)
        # image
        self.frames = frames
        self.frame_index = 0
        self.image = self.frames[0]
        self.rect = self.image.get_frect(topleft = pos)
        self.flip = False

        # movement
        self.direction = pygame.Vector2()
        self.speed = 400
        self.velocity_y = 0
        self.gravity = 2000
        self.collision_sprites = collision_sprites
        self.jump_speed = 900
        self.on_floor = False

        # shooting
        self.create_bullet = create_bullet
        self.can_shoot = True
        self.shoot_time = 0
        self.cooldown = 500

    def input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])

        if keys[pygame.K_SPACE] and self.on_floor:
            self.velocity_y = -self.jump_speed

        if keys[pygame.K_s] and self.can_shoot:
            facing = -1 if self.flip else 1
            self.create_bullet(self.rect.center, facing)
            self.can_shoot = False
            self.shoot_time = pygame.time.get_ticks()
            

    def shoot_timer(self):
        if not self.can_shoot:
            if pygame.time.get_ticks() - self.shoot_time >= self.cooldown:
                self.can_shoot = True

    def move(self, dt):
        # horizontal movement
        self.rect.x += self.direction.x * self.speed * dt
        self.collision('horizontal')

        #vertical
        self.velocity_y += self.gravity * dt
        self.rect.y += self.velocity_y * dt
        self.collision('vertical')

    def collision(self, axis):
        ''' player collision with collision sprites based on axis '''
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.rect):
                if axis == 'horizontal':
                    # set right side of player to left side of collision sprite
                    if self.direction.x > 0: self.rect.right = sprite.rect.left
                    # set left side of player to right side of collision sprite
                    if self.direction.x < 0: self.rect.left = sprite.rect.right

                else:
                    if self.velocity_y > 0: self.rect.bottom = sprite.rect.top
                    if self.velocity_y < 0: self.rect.top = sprite.rect.bottom
                    self.velocity_y = 0

    def check_floor(self):
        feet = pygame.FRect(self.rect.left, self.rect.bottom, self.rect.width, 2) # check right below player
        self.on_floor = feet.collidelist([sprite.rect for sprite in self.collision_sprites]) >= 0

    def animate(self, dt):
        if self.direction.x:
            self.frame_index += 10 * dt # 10 frames per second
            self.flip = self.direction.x < 0
        else:
            self.frame_index = 0
        if not self.on_floor:
            self.frame_index = 1

        image = self.frames[int(self.frame_index) % len(self.frames)] # modulo to wrap animation back and avoid index error
        self.image = pygame.transform.flip(image, self.flip, False)

    def update(self, dt):
        self.shoot_timer()
        self.animate(dt)
        self.check_floor()
        self.input()
        self.move(dt)

class Bullet(Sprite):
    def __init__(self, surf, pos, direction, groups):
        super().__init__(pos, surf, groups)
        self.image = pygame.transform.flip(surf, direction == -1, False)
        self.rect = self.image.get_frect(center = pos)
        self.direction = direction
        self.speed = 850
        self.spawn_time = pygame.time.get_ticks()

    def update(self, dt):
        self.rect.x += self.direction * self.speed * dt
        if pygame.time.get_ticks() - self.spawn_time > 1000:
            # kill if bullet exists for too long
            self.kill()

class Fire(Sprite):
    def __init__(self, surf, groups, player):
        super().__init__((0, 0), surf, groups)
        self.player = player
        self.flip = player.flip
        self.image = pygame.transform.flip(surf, self.flip, False)
        self.spawn_time = pygame.time.get_ticks()
        self.update(0)
    def update(self, dt):
        # stick to the front of the player for 100ms
        if self.flip:
            self.rect.midright = self.player.rect.midleft
        else:
            self.rect.midleft = self.player.rect.midright
        if pygame.time.get_ticks() - self.spawn_time > 100:
            self.kill()
