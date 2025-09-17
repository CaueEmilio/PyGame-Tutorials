import pygame

# Gravity and clamping settings for the game object
gravityStrength = 0.18
maxFallSpeed = 30


class GameObject:
    def __init__(self, x, y, width, height, velocity=(0, 0),
                 enable_gravity=False, gravity_strength=gravityStrength, max_fall_speed=maxFallSpeed,
                 clamp_horizontal=False, screen_width=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.velocity = list(velocity)
        self.surf = None

        # Gravity settings
        self.enable_gravity = enable_gravity
        self.gravity_strength = gravity_strength
        self.max_fall_speed = max_fall_speed

        # Clamping settings
        self.clamp_horizontal = clamp_horizontal
        self.screen_width = screen_width

    def update(self):
        """Update position and apply physics."""
        # Apply horizontal movement
        self.rect.x += self.velocity[0]

        # Horizontal clamping
        if self.clamp_horizontal and self.screen_width is not None:
            self.rect.x = max(0, min(self.screen_width - self.rect.width, self.rect.x))

        # Apply gravity
        if self.enable_gravity:
            self.velocity[1] = min(self.max_fall_speed, self.velocity[1] + self.gravity_strength)

        # Apply vertical movement
        self.rect.y += self.velocity[1]

    def draw(self, screen):
        if self.surf:
            screen.blit(self.surf, self.rect)