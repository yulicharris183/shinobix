import pygame
import random
from character import Character
from game_utils import scale_image, render_game, draw_menu, draw_text, draw_victory_screen, draw_game_over_screen
from enemy import Enemy

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
pygame.display.set_caption("SHINOBI.X")

# Fuentes
font = pygame.font.SysFont("Arial", 40)
# Estados del juego
GAME_MENU = "MENU"
GAME_PLAYING = "PLAYING"
GAME_VICTORY = "VICTORY"
GAME_OVER = "OVER"
game_state = GAME_MENU

# Contador de enemigos derrotados
enemies_defeated = 0

animations = []
animationBasicAttack = []
for i in range(7):
    img = pygame.image.load(f"assets//images//characters//player//movements//player_{i}.png")
    img = scale_image(img, 1)
    animations.append(img)

for i in range(6):
    img = pygame.image.load(f"assets//images//characters//player//attacks//basic_attack//player_basic_attack_{i}.png")
    img = scale_image(img, 1)
    animationBasicAttack.append(img)

animationEnemy = []
for i in range(10):
    img = pygame.image.load(f"assets//images//characters//ninja_enemy//movements//run//Run__{i}.png")
    img = scale_image(img, .15)
    animationEnemy.append(img)

animationEnemyAttack = []
for i in range(10):
    img = pygame.image.load(f"assets//images//characters//ninja_enemy//movements//attack//attack__{i}.png")
    img = scale_image(img, .15)
    animationEnemyAttack.append(img)

# Cargar imágenes de parada (idle)
player_idle = pygame.image.load("assets//images//characters//player//movements//player_stop.png")
player_idle = scale_image(player_idle, 1)

enemy_idle = pygame.image.load("assets//images//characters//ninja_enemy//movements//run//Run__0.png")
enemy_idle = scale_image(enemy_idle, .15)

""" crear jugador de la clase Character  """
player = Character(400, 300, animations, animationBasicAttack, player_idle)

# Lista de enemigos
enemy_list = []

# Variables de tiempo para el spawn
spawn_cooldown = 5000  # 5 segundos
last_spawn_time = pygame.time.get_ticks()

""" definir las variables de movimiento """
move_up = False
move_down = False
move_right = False
move_left = False
attack = False

running = True
while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if game_state == GAME_MENU:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_state = GAME_PLAYING
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        elif game_state == GAME_PLAYING:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    move_up = True
                if event.key == pygame.K_s:
                    move_down = True
                if event.key == pygame.K_d:
                    move_right = True
                if event.key == pygame.K_a:
                    move_left = True
                if event.key == pygame.K_SPACE:
                    attack = True
                if event.key == pygame.K_ESCAPE:
                    game_state = GAME_MENU
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    move_up = False
                if event.key == pygame.K_s:
                    move_down = False
                if event.key == pygame.K_d:
                    move_right = False
                if event.key == pygame.K_a:
                    move_left = False            
                if event.key == pygame.K_SPACE:
                    attack = False
        
        elif game_state == GAME_VICTORY or game_state == GAME_OVER:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Reiniciar el juego
                    enemies_defeated = 0
                    enemy_list = []
                    player.health = player.max_health
                    player.shape.x, player.shape.y = 400, 300
                    game_state = GAME_PLAYING
                if event.key == pygame.K_ESCAPE:
                    running = False

    if game_state == GAME_MENU:
        draw_menu(screen, font)
    
    elif game_state == GAME_VICTORY:
        draw_victory_screen(screen, font)
    
    elif game_state == GAME_OVER:
        draw_game_over_screen(screen, font)

    elif game_state == GAME_PLAYING:
        # Temporizador de enemigos
        current_time = pygame.time.get_ticks()
        if current_time - last_spawn_time >= spawn_cooldown:
            spawn_x = random.choice([0, 1280])
            spawn_y = random.randint(0, 720)
            new_enemy = Enemy(spawn_x, spawn_y, animationEnemy, animationEnemyAttack, enemy_idle)
            enemy_list.append(new_enemy)
            last_spawn_time = current_time 
            print(f"¡Nuevo enemigo aparecido! Total: {len(enemy_list)}")

        # fill the screen with a color
        screen.fill((0,0,20))

        # RENDER YOUR GAME HERE
        enemies_defeated += render_game(screen, player, move_up, move_down, move_right, move_left, attack, enemy_list)
        
        # Mostrar contador de derrotas
        draw_text(screen, f"Enemigos derrotados: {enemies_defeated}/10", font, (255, 255, 255), 200, 50)

        # Condición de victoria
        if enemies_defeated >= 10:
            game_state = GAME_VICTORY
        
        # Condición de derrota
        if player.health <= 0:
            game_state = GAME_OVER

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()


