import pygame

def scale_image(image, scale):
    """Escala una imagen por un factor determinado."""
    w = image.get_width()
    h = image.get_height()
    return pygame.transform.scale(image, (w * scale, h * scale))

def render_game(screen, player, move_up, move_down, move_right, move_left, attack, enemy_list):
    """Actualiza y dibuja el estado del juego. Retorna la cantidad de enemigos derrotados en este frame."""
    defeated_count = 0
    is_moving = any([move_up, move_down, move_right, move_left])
    # Determinar el estado prioritario del jugador

    if attack:
        player.update_action(2) # 2: Atacando
        # Lógica de daño para cada enemigo en la lista
        for enemy in enemy_list:
            if player.shape.colliderect(enemy.shape):
                if player.frame_index == 3: # Impacto en frame 3
                    enemy.take_damage(10)
    elif is_moving:
        player.update_action(1) # 1: Caminando
    else:
        player.update_action(0) # 0: Parado

    # Mover al personaje si está en estado de caminar
    if is_moving:
        dx, dy = 0, 0
        if move_up:
            dy = -5
        if move_down:
            dy = 5
        if move_right:
            dx = 5
        if move_left:
            dx = -5
        player.move(dx, dy)

    # Actualizar IA, animaciones y dibujo de todos los enemigos
    for enemy in enemy_list[:]: # Usamos una copia [:] para poder eliminar elementos con seguridad
        if enemy.health > 0:
            enemy.ai(player)
            enemy.update()
            enemy.draw(screen)
            
            # Daño al jugador: Si el enemigo está en frame de ataque y colisiona
            if enemy.action == 2 and enemy.frame_index == 3:
                if enemy.shape.colliderect(player.shape):
                    player.take_damage(0.5) # Daño continuo mientras colisionan en ataque
        else:
            enemy_list.remove(enemy) # Eliminar de la lista si murió
            defeated_count += 1

    # Actualizar animación y dibujar jugador
    player.update()
    player.draw(screen)
    # Dibujar barra de vida del jugador
    player.draw_health_bar(screen, 50, 80, 200, 20)
    
    return defeated_count

def draw_text(screen, text, font, color, x, y):
    """Dibuja texto en la pantalla."""
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y))
    screen.blit(img, rect)

def draw_menu(screen, font):
    """Dibuja el menú principal."""
    screen.fill((20, 20, 40)) # Fondo azul oscuro
    
    # Título
    draw_text(screen, "SHINOBI.X", font, (255, 255, 255), 640, 200)
    
    # Opciones
    draw_text(screen, "Presiona ESPACIO para Jugar", font, (200, 200, 200), 640, 400)
    draw_text(screen, "Presiona ESC para Salir", font, (200, 200, 200), 640, 450)

def draw_victory_screen(screen, font):
    """Dibuja la pantalla de victoria."""
    screen.fill((20, 60, 20)) # Fondo verde oscuro
    
    # Mensaje de Victoria
    draw_text(screen, "¡FELICIDADES, HAS GANADO!", font, (255, 255, 255), 640, 200)
    draw_text(screen, "Derrotaste a 10 enemigos", font, (200, 200, 200), 640, 300)
    
    # Opciones
    draw_text(screen, "Presiona ESPACIO para Reiniciar", font, (220, 220, 220), 640, 450)
    draw_text(screen, "Presiona ESC para Salir", font, (220, 220, 220), 640, 500)

def draw_game_over_screen(screen, font):
    """Dibuja la pantalla de Game Over."""
    screen.fill((60, 20, 20)) # Fondo rojo oscuro
    
    # Mensaje de Derrota
    draw_text(screen, "HAS SIDO DERROTADO", font, (255, 255, 255), 640, 200)
    
    # Opciones
    draw_text(screen, "Presiona ESPACIO para Reintentar", font, (220, 220, 220), 640, 450)
    draw_text(screen, "Presiona ESC para Salir", font, (220, 220, 220), 640, 500)
