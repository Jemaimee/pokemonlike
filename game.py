import pygame

from engine.player import player
from engine.map import map

class Game:
    def __init__(self,screen_width, screen_height,debug_state):
        self.debug_state = debug_state == 1
        print(self.debug_state)
        pygame.init()
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.clock = pygame.time.Clock()
        self.running = True
        self.scale_factor = round(screen_height/240)
        self.player = player(100, 100, self.scale_factor, self.debug_state)
        self.map = map(self.scale_factor) 
        
        
    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            self.update(dt)
            self.handle_event()
            self.draw()
            print(self.player.x)
    def handle_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYUP:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_d] or keys[pygame.K_q] or [pygame.K_s] or keys[pygame.K_z]:
                    self.player.moving =False
    def update(self,dt):
        self.player.move(dt)
        self.map.move_offset(self.player.speed, dt, self.player.sprinting)
        self.player.animate_movement()
    def draw(self):
        self.screen.fill((0, 0, 0))
        self.map.draw_terrain(self.screen)
        self.player.update(self.screen)
        self.map.draw_decoration(self.screen, self.player.x, self.player.y,self.scale_factor)
        pygame.display.flip()  
        
