
import pygame, time, sys
class SceneManager:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.scenes = {}
        self.context = {}
    def register(self, name, func):
        self.scenes[name] = func
    def go(self, name):
        func = self.scenes.get(name)
        if not func:
            raise KeyError("Scene not found: "+name)
        func()
    def wait_for_click(self, timeout=None):
        start = time.time()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN and event.button==1:
                    return True
            if timeout and (time.time()-start) > timeout:
                return False
            self.clock.tick(60)
    def set_context(self, key, value):
        self.context[key] = value
    def get_context(self, key, default=None):
        return self.context.get(key, default)
