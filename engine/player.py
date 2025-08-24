import pygame

class player:
    
    def __init__(self, x, y, scale_factor, debug_state):
        self.debug_state = debug_state 
        self.x = x 
        self.y = y
        self.scale_factor = scale_factor
        self.sprite = pygame.image.load('C:/Users/aurel/VScode/python/pokemon/assets/images/player/player.png') 
        self.frame = self.sprite.subsurface(0, 0, 48, 48)
        self.frame = pygame.transform.scale(self.frame, (self.scale_factor*48,self.scale_factor*48))
        self.speed = 300
        self.direction = 'down'
        self.moving= False
        self.anim_timer = 0
        self.frame_counter = 0
        self.can_move = True
        
               
        self.health = 100
        self.exp = 0
        self.inventory = []
        
        

    def update(self, screen):
        self.player_full_hitbox = pygame.Rect(self.x+(48*(self.scale_factor/3)), self.y+(48*(self.scale_factor/2.5)),(48*(self.scale_factor/3)),(48*(self.scale_factor/2)))
        self.player_feet_hitbox = pygame.Rect(self.x+(48*(self.scale_factor/3)), self.y+(48*(self.scale_factor/1.30)),(48*(self.scale_factor/3)),(48*(self.scale_factor/8)))           
        self.rect = self.frame.get_rect(topleft=(self.x, self.y))
        screen.blit(self.frame, self.rect)
        if self.debug_state:
            self.debug(screen)
    
    def move(self, dt):
        keys = pygame.key.get_pressed()
        self.check_can_move(keys)
        if keys[pygame.K_LSHIFT]:
            self.walking = False
            self.sprinting = True
        else:
            self.walking = True
            self.sprinting = False
        if self.can_move == True:
            if keys[pygame.K_z]:
                self.direction = 'up'
                self.moving = True
                self.y -= self.speed * dt * (1.3 if self.sprinting else 1)
                
            if keys[pygame.K_s]:
                self.direction = 'down'
                self.moving = True
                self.y += self.speed * dt * (1.3 if self.sprinting else 1)
                
            if keys[pygame.K_q]:
                self.direction = 'left'
                self.moving = True
                self.x -= self.speed * dt * (1.3 if self.sprinting else 1)
                
            if keys[pygame.K_d]:
                self.direction = 'right'
                self.moving = True
                self.x += self.speed * dt * (1.3 if self.sprinting else 1)

           
    def check_can_move(self, keys):
        if keys[pygame.K_s] and keys[pygame.K_z]:
                self.can_move = False
                self.direction = 'down'
                self.moving = False
        elif keys[pygame.K_d] and keys[pygame.K_q]:
                self.can_move = False
                self.direction = 'down'
                self.moving = False
        else:
            self.can_move = True
    def get_frame(self, row, num_frames, frameheight=48, framewidth=48):
        frames = []
        for i in range(num_frames):
            rect = pygame.Rect(i* framewidth, row * frameheight, framewidth, frameheight)
            frame = self.sprite.subsurface(rect)
            frame = pygame.transform.scale(frame,(self.scale_factor*48, self.scale_factor*48))
            frames.append(frame)        
        return frames
    def animate_movement(self):
        if self.direction == 'down' and self.moving:           
            if self.frame_counter == 0:
                frames = self.get_frame(3, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'up' and self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(5, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'right' and self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(4, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'left' and self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(4, 6)
                self.frame = pygame.transform.flip(frames[self.anim_timer], True, False)
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0 
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'down' and not self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(0, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'up' and not self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(2, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'right' and not self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(1, 6)
                self.frame = frames[self.anim_timer]
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
                
        elif self.direction == 'left' and not self.moving:
            if self.frame_counter == 0:
                frames = self.get_frame(1, 6)
                self.frame = pygame.transform.flip(frames[self.anim_timer], True, False)
                self.anim_timer += 1
                if self.anim_timer == 5: 
                    self.anim_timer = 0 
                self.frame_counter = 8
            else:
                self.frame_counter -= 1
    def debug(self,screen):
              pygame.draw.rect(screen, (255,0,0,120),self.player_full_hitbox, 2)
              pygame.draw.rect(screen, (0,255,0,120),self.player_feet_hitbox, 2)