import sys, os, json, random, time
import pygame
from config import WIDTH, HEIGHT, FPS, ASSETS_DIR, DATA_DIR, AUDIO_DIR, IMAGES_DIR
from utils.scene_manager import SceneManager
from utils.data_loader import DataLoader

pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PROJECT_UMAMUSUME")
clock = pygame.time.Clock()

data_loader = DataLoader(DATA_DIR)
horses_data = data_loader.load_json("horse_data.json", default={})
save_data = data_loader.load_json("save_data.json", default={})

scene_manager = SceneManager(screen, clock)

def scene_press_start():
    font = pygame.font.SysFont(None, 60)
    text = font.render("PRESS START - click anywhere", True, (255,255,255))
    screen.fill((20,20,40))
    screen.blit(text, text.get_rect(center=(WIDTH//2, HEIGHT//2)))
    pygame.display.flip()
    clicked = scene_manager.wait_for_click(timeout=None)
    if clicked:
        scene_manager.go("loading")

def scene_loading():
    images_path = os.path.join(IMAGES_DIR, "ui", "loading")
    frames = []
    if os.path.isdir(images_path):
        for fn in sorted(os.listdir(images_path)):
            if fn.lower().endswith((".png",".jpg")):
                try:
                    frames.append(pygame.image.load(os.path.join(images_path,fn)).convert_alpha())
                except Exception:
                    pass
    start = time.time()
    while time.time() - start < 2.0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
        if frames:
            idx = int(((time.time()-start)*10) % len(frames))
            screen.fill((0,0,0))
            frame = pygame.transform.scale(frames[idx], (WIDTH, HEIGHT))
            screen.blit(frame, (0,0))
        else:
            screen.fill((0,0,0))
            font = pygame.font.SysFont(None, 48)
            screen.blit(font.render("LOADING...", True, (255,255,255)), (WIDTH//2-100, HEIGHT//2))
        pygame.display.flip()
        clock.tick(FPS)
    scene_manager.go("menu")

def scene_menu():
    font = pygame.font.SysFont(None, 48)
    bg = None
    bgpath = os.path.join(IMAGES_DIR, "ui", "menu_main_bg.png")
    if os.path.exists(bgpath):
        try:
            bg = pygame.image.load(bgpath).convert()
        except Exception:
            bg = None
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx,my = pygame.mouse.get_pos()
                if my < HEIGHT//2:
                    scene_manager.go("horse_select")
                    return
                else:
                    scene_manager.go("horse_select")
                    return
        screen.fill((30,30,60))
        if bg:
            screen.blit(pygame.transform.scale(bg,(WIDTH,HEIGHT)), (0,0))
        else:
            screen.blit(font.render("MENU - Click top for RACE, bottom for TRAIN", True, (255,255,255)), (100,100))
        pygame.display.flip()
        clock.tick(FPS)

def scene_horse_select():
    names = ["TM_Opera_O","Agnes_Tachyon","Gold_Ship","Oguri_Cap","Vodka"]
    font = pygame.font.SysFont(None, 36)
    last_click = None
    selected = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx,my = pygame.mouse.get_pos()
                slot = int(mx // (WIDTH/5))
                if 0 <= slot < 5:
                    now = time.time()
                    if last_click and now - last_click < 0.5 and selected == slot:
                        chosen = names[slot]
                        scene_manager.set_context("chosen_horse", chosen)
                        scene_manager.go("menu")
                        return
                    selected = slot
                    last_click = now
        screen.fill((10,10,20))
        for i,name in enumerate(names):
            x = int(i*(WIDTH/5)+WIDTH/10) - 60
            y = HEIGHT//2 - 60
            pygame.draw.rect(screen, (50,50,100) if i==selected else (30,30,60), (i*(WIDTH/5)+20, y, WIDTH/5-40, 120))
            screen.blit(font.render(name, True, (255,255,255)), (i*(WIDTH/5)+40, y+40))
        pygame.display.flip()
        clock.tick(FPS)

def scene_training():
    font = pygame.font.SysFont(None, 36)
    days_left = 7
    energy = 100
    mood = "good"
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx,my = pygame.mouse.get_pos()
                if mx > WIDTH-200 and my > HEIGHT-100:
                    days_left -= 1
                    energy = min(100, energy + 10)
                    if days_left <= 0:
                        scene_manager.go("race")
                        return
        screen.fill((18,60,18))
        screen.blit(font.render(f"TRAINING - days left: {days_left}", True, (255,255,255)), (40,40))
        screen.blit(font.render(f"Energy: {energy}", True, (255,255,255)), (40,100))
        screen.blit(font.render(f"Mood: {mood}", True, (255,255,255)), (40,140))
        pygame.draw.rect(screen, (200,0,0), (WIDTH-200, HEIGHT-90, 160, 60))
        screen.blit(font.render("NEXT", True, (255,255,255)), (WIDTH-170, HEIGHT-60))
        pygame.display.flip()
        clock.tick(FPS)

def scene_race():
    font = pygame.font.SysFont(None, 36)
    chosen = scene_manager.get_context("chosen_horse", "TM_Opera_O")
    results = ["TM_Opera_O","Agnes_Tachyon","Gold_Ship","Oguri_Cap","Vodka"]
    random.shuffle(results)
    if chosen not in results:
        results[-1] = chosen
    start = time.time()
    while time.time() - start < 3.0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
        screen.fill((60,30,10))
        screen.blit(font.render("RACE IN PROGRESS...", True, (255,255,255)), (WIDTH//2-150, HEIGHT//2-20))
        pygame.display.flip()
        clock.tick(FPS)
    scene_manager.set_context("last_results", results[:5])
    scene_manager.go("results")

def scene_results():
    font = pygame.font.SysFont(None, 36)
    results = scene_manager.get_context("last_results", ["-","-","-","-","-"])
    start = time.time()
    while time.time() - start < 3.0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
        screen.fill((10,10,30))
        screen.blit(font.render("RESULTS (top 5):", True, (255,255,255)), (40,40))
        for i,name in enumerate(results[:5], start=1):
            screen.blit(font.render(f"{i}. {name}", True, (255,255,255)), (80, 80 + i*40))
        pygame.display.flip()
        clock.tick(FPS)
    scene_manager.go("menu")

scene_manager.register("press_start", scene_press_start)
scene_manager.register("loading", scene_loading)
scene_manager.register("menu", scene_menu)
scene_manager.register("horse_select", scene_horse_select)
scene_manager.register("training", scene_training)
scene_manager.register("race", scene_race)
scene_manager.register("results", scene_results)

scene_manager.go("press_start")
pygame.quit()
