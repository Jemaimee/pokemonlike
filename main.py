import pygame
import json

from game import Game




if __name__ == '__main__':
    
    def load_settings(path="setting.json"):
        with open(path) as f:
            return json.load(f)

    settings = load_settings()
    
    game = Game(settings["SCREEN_WIDTH"],settings["SCREEN_HEIGHT"],settings["DEBUG"])
    game.run()