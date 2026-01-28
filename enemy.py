import pygame
import math
from character import Character

class Enemy(Character):
    def __init__(self, x, y, animations, animationBasicAttack, idle_image):
        super().__init__(x, y, animations, animationBasicAttack, idle_image)
        self.speed = 2 # El enemigo suele ser un poco más lento que el jugador
        self.last_attack_time = 0
        self.attack_cooldown = 1000 # 1 segundo entre ataques

    def ai(self, player):
        """Lógica para perseguir al jugador."""
        # Calculamos la distancia proporcional en X e Y hacia el jugador
        dx = player.shape.centerx - self.shape.centerx
        dy = player.shape.centery - self.shape.centery
        
        # Calculamos la distancia total (hipotenusa)
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 40: # Si no está ya encima del jugador (ajustado para que se vea el ataque)
            # Normalizamos el movimiento para que no vaya más rápido en diagonal
            dx = (dx / distance) * self.speed
            dy = (dy / distance) * self.speed
            
            self.update_action(1) # Estado caminando
            self.move(dx, dy)
        else:
            # Si está cerca, intenta atacar
            current_time = pygame.time.get_ticks()
            if current_time - self.last_attack_time >= self.attack_cooldown:
                self.update_action(2) # Estado atacando
                self.last_attack_time = current_time
            else:
                self.update_action(0) # Esperar cooldown

    def take_damage(self, amount):
        """Recibir daño."""
        self.health -= amount
        print(f"Enemigo herido! Vida restante: {self.health}")
        if self.health <= 0:
            print("Enemigo derrotado!")

    def draw(self, screen):
        """Dibuja al enemigo y su barra de vida."""
        super().draw(screen)
        if self.health > 0:
            # Usar el nuevo método de la clase padre
            x = self.shape.centerx - 30
            y = self.shape.top - 15
            self.draw_health_bar(screen, x, y, 60, 8)