#!/usr/bin/env python3
"""
Eye-Controlled Maze Game
Hauptprogramm das Eye-Tracking und Spiel verbindet
"""

import cv2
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
    print("\nViel Spaß!\n")

    running = True
    show_camera = True

    try:
        while running:
            # Eye Tracking aktualisieren
            camera_frame, eye_position = eye_tracker.update()

            # Spieler-Position mit Augendaten aktualisieren
            game.update_player_from_eye(eye_position)

            # Spiel zeichnen
            game.draw()
            game.tick(60)

            # Kamera-Feed anzeigen (optional)
            if camera_frame is not None and show_camera:
                cv2.imshow('Eye Tracker', camera_frame)

            # Event-Handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        game.reset()
                    elif event.key == pygame.K_c:
                        # Toggle Kamera-Anzeige
                        show_camera = not show_camera
                        if not show_camera:
                            cv2.destroyAllWindows()

            # OpenCV Event-Handling
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                running = False

    except KeyboardInterrupt:
        print("\nBeendet durch Benutzer")
    finally:
        print("Räume auf...")
        eye_tracker.release()
        game.quit()
        print("Fertig!")


if __name__ == "__main__":
    main()
