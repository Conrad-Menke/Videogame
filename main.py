#!/usr/bin/env python3
"""
Eye-Controlled Maze Game
Hauptprogramm das Eye-Tracking und Spiel verbindet
"""

import pygame
from eye_tracker import EyeTracker
from maze_game import MazeGame


def main():
    print("=== Eye-Controlled Maze Game ===")
    print("Initialisiere Eye Tracker...")

    # Eye Tracker initialisieren
    eye_tracker = EyeTracker()

    print("Initialisiere Spiel...")
    # Spiel initialisieren
    game = MazeGame(width=800, height=600)

    print("\nSteuerung:")
    print("- Bewege deine Augen um den blauen Ball zu steuern")
    print("- Erreiche den grünen Kreis um zu gewinnen")
    print("- R: Spiel neustarten")
    print("- Q oder ESC: Beenden")
    print("\nHinweis: Kamera-Feed wird nicht angezeigt (opencv-headless)")
    print("Viel Spaß!\n")

    running = True

    try:
        while running:
            # Eye Tracking aktualisieren
            camera_frame, eye_position = eye_tracker.update()

            # Spieler-Position mit Augendaten aktualisieren
            game.update_player_from_eye(eye_position)

            # Spiel zeichnen
            game.draw()
            game.tick(60)

            # Event-Handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        game.reset()

    except KeyboardInterrupt:
        print("\nBeendet durch Benutzer")
    finally:
        print("Räume auf...")
        eye_tracker.release()
        game.quit()
        print("Fertig!")


if __name__ == "__main__":
    main()
