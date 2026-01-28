import pygame

class Character:
    def __init__(self, x, y, animations, animationBasicAttack, idle_image):
        """ inicializar personaje """
        self.flip = False
        self.animations = animations
        self.animationBasicAttack = animationBasicAttack
        self.idle_image = idle_image

        """ imagen de la animación que se está mostrando actualmente """
        self.frame_index = 0

        """ tiempo de actualización de la animación """
        self.update_time = pygame.time.get_ticks()

        """ imagen del personaje """
        self.image = self.animations[self.frame_index]

        """ rectángulo del personaje """
        self.shape = self.image.get_rect()
        self.shape.center = (x, y)

        """ Estado del personaje (0: parado, 1: caminando, 2: atacando) """
        self.action = 0

        """ Sistema de salud """
        self.health = 100
        self.max_health = 100

    def take_damage(self, amount):
        """Recibir daño."""
        self.health -= amount
        if self.health < 0:
            self.health = 0
        return self.health <= 0

    def draw_health_bar(self, screen, x, y, width=100, height=10):
        """Dibuja una barra de salud."""
        # Fondo (rojo)
        pygame.draw.rect(screen, (255, 0, 0), (x, y, width, height))
        # Salud actual (verde)
        health_ratio = self.health / self.max_health
        pygame.draw.rect(screen, (0, 255, 0), (x, y, width * health_ratio, height))
    

    def update(self):
        # Seleccionar la lista de animaciones correcta
        animation_list = self.animations
        if self.action == 1:
            animation_list = self.animations
        elif self.action == 2:
            animation_list = self.animationBasicAttack
        
        # Si está parado, mostramos la imagen idle
        if self.action == 0:
            self.image = self.idle_image
            self.frame_index = 0
            return

        # Lógica de animación común
        cooldown = 100
        self.image = animation_list[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >= cooldown:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
            
            # Si termina la animación
            if self.frame_index >= len(animation_list):
                if self.action == 2: # Si estaba atacando, vuelve a estar parado
                    self.action = 0
                self.frame_index = 0

    def update_action(self, new_action):
        # Solo cambia de acción si es diferente a la actual
        if new_action != self.action:
            # Si ya está atacando, no permitimos cambiar de estado hasta que termine 
            # (opcional, pero suele ser mejor para que la animación se vea completa)
            if self.action == 2 and new_action != 2:
                # Comprobamos si la animación de ataque ya terminó
                if self.frame_index < len(self.animationBasicAttack) - 1:
                    return # No cambiamos de estado aún

            self.action = new_action

            
            self.frame_index = 0
            self.update_time = pygame.time.get_ticks()

    def draw(self, screen):
        image_flip = pygame.transform.flip(self.image, self.flip, False)
        screen.blit(image_flip, self.shape)
        #pygame.draw.rect(screen, (255,255,0), self.shape)

    """ se realiza el movimiento del personaje """
    def move(self, delta_x, delta_y):

        if delta_x > 0:
            self.flip = False
        if delta_x < 0:
            self.flip = True

        """ se acumula el movimiento tanto en x como en y """
        self.shape.x += delta_x
        self.shape.y += delta_y