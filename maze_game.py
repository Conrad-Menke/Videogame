"""
Labyrinth-Spiel das mit Augensteuerung gespielt werden kann
"""

import pygame
import numpy as np


class MazeGame:
    def __init__(self, width=800, height=600):
        """Initialisiert das Labyrinth-Spiel"""
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Eye-Controlled Maze Game")

        # Farben
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.RED = (255, 0, 0)
        self.GREEN = (0, 255, 0)
        self.BLUE = (0, 0, 255)
        self.YELLOW = (255, 255, 0)
        self.GRAY = (128, 128, 128)

        # Spieler
        self.player_radius = 15
        self.player_x = 50
        self.player_y = 50
        self.player_speed = 3

        # Ziel
        self.goal_x = width - 50
        self.goal_y = height - 50
        self.goal_radius = 20

        # Labyrinth (Wände als Rechtecke: [x, y, width, height])
        self.walls = self.create_maze()

        # Spielstatus
        self.won = False
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

        # Deadzone für die Steuerung (weniger empfindlich in der Mitte)
        self.deadzone = 0.15

    def create_maze(self):
        """Erstellt ein Labyrinth mit Wänden"""
        walls = []

        # Außenwände
        walls.append(pygame.Rect(0, 0, self.width, 10))  # Oben
        walls.append(pygame.Rect(0, 0, 10, self.height))  # Links
        walls.append(pygame.Rect(0, self.height - 10, self.width, 10))  # Unten
        walls.append(pygame.Rect(self.width - 10, 0, 10, self.height))  # Rechts

        # Innere Wände - Labyrinth-Design
        walls.append(pygame.Rect(150, 0, 10, 200))
        walls.append(pygame.Rect(300, 100, 10, 300))
        walls.append(pygame.Rect(100, 250, 200, 10))
        walls.append(pygame.Rect(450, 0, 10, 350))
        walls.append(pygame.Rect(150, 350, 300, 10))
        walls.append(pygame.Rect(600, 150, 10, 300))
        walls.append(pygame.Rect(500, 450, 300, 10))
        walls.append(pygame.Rect(200, 450, 10, 150))
        walls.append(pygame.Rect(100, 400, 100, 10))
        walls.append(pygame.Rect(450, 200, 150, 10))
        walls.append(pygame.Rect(650, 300, 100, 10))

        return walls

    def update_player_from_eye(self, eye_pos):
        """Bewegt den Spieler basierend auf der Augenposition"""
        if self.won:
            return

        # eye_pos ist (x, y) mit Werten von 0-1
        # 0.5, 0.5 ist die Mitte
        eye_x, eye_y = eye_pos

        # Bewegung berechnen (relativ zur Bildschirmmitte)
        dx = (eye_x - 0.5) * 2  # -1 bis 1
        dy = (eye_y - 0.5) * 2  # -1 bis 1

        # Deadzone anwenden
        if abs(dx) < self.deadzone:
            dx = 0
        if abs(dy) < self.deadzone:
            dy = 0

        # Neue Position berechnen
        new_x = self.player_x + dx * self.player_speed
        new_y = self.player_y + dy * self.player_speed

        # Kollisionsprüfung
        new_rect = pygame.Rect(
            new_x - self.player_radius,
            new_y - self.player_radius,
            self.player_radius * 2,
            self.player_radius * 2
        )

        # Prüfe Kollision mit allen Wänden
        collision = False
        for wall in self.walls:
            if new_rect.colliderect(wall):
                collision = True
                break

        # Nur bewegen wenn keine Kollision
        if not collision:
            self.player_x = new_x
            self.player_y = new_y

        # Prüfe ob Ziel erreicht wurde
        distance_to_goal = np.sqrt(
            (self.player_x - self.goal_x) ** 2 + (self.player_y - self.goal_y) ** 2
        )
        if distance_to_goal < (self.player_radius + self.goal_radius):
            self.won = True

    def draw(self):
        """Zeichnet das Spiel"""
        self.screen.fill(self.BLACK)

        # Wände zeichnen
        for wall in self.walls:
            pygame.draw.rect(self.screen, self.GRAY, wall)

        # Ziel zeichnen
        pygame.draw.circle(
            self.screen,
            self.GREEN,
            (int(self.goal_x), int(self.goal_y)),
            self.goal_radius
        )

        # Spieler zeichnen
        pygame.draw.circle(
            self.screen,
            self.BLUE if not self.won else self.YELLOW,
            (int(self.player_x), int(self.player_y)),
            self.player_radius
        )

        # Anleitung
        instruction = self.small_font.render(
            "Bewege deine Augen um den Ball zu steuern",
            True,
            self.WHITE
        )
        self.screen.blit(instruction, (10, 10))

        # Gewonnen Text
        if self.won:
            win_text = self.font.render("GEWONNEN!", True, self.YELLOW)
            text_rect = win_text.get_rect(center=(self.width // 2, self.height // 2))
            self.screen.blit(win_text, text_rect)

            restart_text = self.small_font.render(
                "Drücke 'R' zum Neustarten",
                True,
                self.WHITE
            )
            restart_rect = restart_text.get_rect(
                center=(self.width // 2, self.height // 2 + 40)
            )
            self.screen.blit(restart_text, restart_rect)

        pygame.display.flip()

    def reset(self):
        """Setzt das Spiel zurück"""
        self.player_x = 50
        self.player_y = 50
        self.won = False

    def tick(self, fps=60):
        """Tickt die Clock"""
        self.clock.tick(fps)

    def quit(self):
        """Beendet pygame"""
        pygame.quit()
