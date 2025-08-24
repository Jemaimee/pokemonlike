import pygame
import csv
import os


class map():
    def __init__(self, scale_factor):
        self.scale_factor = (scale_factor*3)/4
        self.read_csv()
        self.load_tiles()
        self.xoffset = 0
        self.yoffset = 0
        
    def read_csv(self):
        self.terrain_csv = []
        terrain_layer_path = os.path.join("assets", "images", "map", "terrain_layer.csv")
        with open(terrain_layer_path,newline='',encoding='utf-8') as file:
            reader = csv.reader(file)
            for line in reader:
                line_int = [int(value) for value in line]
                self.terrain_csv.append(line_int)
        self.decoration_csv = []
        decoration_layer_path = os.path.join("assets", "images", "map", "decoration_layer.csv")
        with open(decoration_layer_path,newline='',encoding='utf-8') as file:
            reader = csv.reader(file)
            for line in reader:
                line_int = [int(value) for value in line]
                self.decoration_csv.append(line_int)
    def load_tiles(self):
        self.terrain_tiles = []
        terrain_tileset_path = os.path.join("assets", "images", "map", "tileset", "terrain_tileset.png")
        terrain_tileset = pygame.image.load(terrain_tileset_path).convert_alpha()
        for y in range(0, terrain_tileset.get_height(), 16):
            for x in range(0, terrain_tileset.get_width(), 16):
                rect = pygame.Rect(x, y, 16, 16)
                tile = terrain_tileset.subsurface(rect)
                tile = pygame.transform.scale(tile,(16*self.scale_factor,16*self.scale_factor))
                self.terrain_tiles.append(tile)
        self.decoration_tiles = []
        decoration_tileset_path = os.path.join("assets", "images", "map", "tileset", "decoration_tileset.png")
        decoration_tileset = pygame.image.load(decoration_tileset_path).convert_alpha()
        for y in range(0, decoration_tileset.get_height(), 16):
            for x in range(0, decoration_tileset.get_width(), 16):
                rect = pygame.Rect(x, y, 16, 16)
                tile = decoration_tileset.subsurface(rect)
                tile = pygame.transform.scale(tile,(16*self.scale_factor,16*self.scale_factor))
                self.decoration_tiles.append(tile)
    def draw_terrain(self, screen):
        for y, row in enumerate(self.terrain_csv):
            for x, tile_id in enumerate(row):
                screen.blit(self.terrain_tiles[tile_id], (x * (16*self.scale_factor) + self.xoffset, y * (16*self.scale_factor)+ self.yoffset))      
    def draw_decoration(self,screen,player_x, player_y,player_scale_factor):
        for y, row in enumerate(self.decoration_csv):
            for x, tile_id in enumerate(row):
                if tile_id != -1:
                    overlaping = self.check_overlap(player_x, player_y,player_scale_factor, x, y,screen)
                    if overlaping:
                        self.decoration_tiles[tile_id].set_alpha(128)
                    else:
                        self.decoration_tiles[tile_id].set_alpha(256)
                    screen.blit(self.decoration_tiles[tile_id], (x * (16*self.scale_factor) + self.xoffset, y * (16*self.scale_factor) + self.yoffset))
                
    def check_overlap(self, player_x, player_y,player_scale_factor, tile_x, tile_y,screen):
        tile_rect = pygame.Rect(tile_x* (16*self.scale_factor)+self.xoffset, tile_y* (16*self.scale_factor)+ self.yoffset, (16*self.scale_factor), (16*self.scale_factor))
        player_rect = pygame.Rect(player_x+(48*(player_scale_factor/3)), player_y+(48*(player_scale_factor/2.5)),(48*(player_scale_factor/3)),(48*(player_scale_factor/2)))
        if tile_rect.colliderect(player_rect):
            return True
        else:
            return False
    def move_offset(self,speed, dt, sprinting):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_z]:
            self.yoffset += speed * dt * (1.3 if sprinting else 1)
            
        if keys[pygame.K_s]:
            self.yoffset -= speed * dt * (1.3 if sprinting else 1)
            
        if keys[pygame.K_q]:
            self.xoffset += speed * dt * (1.3 if sprinting else 1)
            
        if keys[pygame.K_d]:
            self.xoffset -= speed * dt * (1.3 if sprinting else 1)


