# Eye-Controlled Maze Game

Ein interaktives Labyrinth-Spiel, das mit deinen Augen gesteuert wird! Nutze deine Webcam und Eye-Tracking-Technologie, um einen Ball durch ein Labyrinth zu navigieren.

## Features

- **Eye-Tracking**: Nutzt MediaPipe und OpenCV für präzise Augenverfolgung
- **Echtzeit-Steuerung**: Bewege deine Augen, um den Spieler zu steuern
- **Labyrinth-Spiel**: Navigiere durch Hindernisse zum Ziel
- **Live-Kamera-Feed**: Sieh die erkannte Augenposition in Echtzeit
- **Responsive Steuerung**: Deadzone-System für flüssige Bewegungen

## Anforderungen

- Python 3.8 oder höher
- Webcam
- Windows, macOS oder Linux

## Installation

1. Repository klonen:
```bash
git clone <repository-url>
cd Videogame
```

2. Virtuelle Umgebung erstellen (empfohlen):
```bash
python -m venv venv

# Aktivieren:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. Abhängigkeiten installieren:
```bash
pip install -r requirements.txt
```

## Verwendung

Starte das Spiel mit:
```bash
python main.py
```

### Steuerung

- **Augenbewegung**: Bewege deine Augen, um den blauen Ball zu steuern
  - Nach links schauen → Ball bewegt sich nach links
  - Nach rechts schauen → Ball bewegt sich nach rechts
  - Nach oben schauen → Ball bewegt sich nach oben
  - Nach unten schauen → Ball bewegt sich nach unten

- **Tastatur**:
  - `R`: Spiel neustarten
  - `C`: Kamera-Ansicht ein-/ausblenden
  - `Q` oder `ESC`: Spiel beenden

### Spielziel

Navigiere den blauen Ball zum grünen Zielkreis, ohne die grauen Wände zu berühren!

## Projektstruktur

```
Videogame/
├── main.py              # Hauptprogramm
├── eye_tracker.py       # Eye-Tracking Modul
├── maze_game.py         # Labyrinth-Spiel Logik
├── requirements.txt     # Python-Abhängigkeiten
└── README.md           # Diese Datei
```

## Technische Details

### Eye-Tracking (eye_tracker.py)
- Nutzt **MediaPipe Face Mesh** für Gesichtserkennung
- Verfolgt Iris-Landmarks für präzise Augenpositionierung
- Normalisiert Koordinaten auf 0-1 Bereich
- Zeigt Live-Visualisierung der erkannten Augen

### Labyrinth-Spiel (maze_game.py)
- Implementiert mit **Pygame**
- Kollisionserkennung für Wände
- Deadzone-System für sanfte Steuerung
- Anpassbares Labyrinth-Layout

### Integration (main.py)
- Verbindet Eye-Tracking mit Spiel-Engine
- 60 FPS für flüssiges Gameplay
- Dual-Window-System (Kamera + Spiel)

## Tipps für beste Ergebnisse

1. **Beleuchtung**: Achte auf gute, gleichmäßige Beleuchtung deines Gesichts
2. **Kamera-Position**: Platziere die Kamera auf Augenhöhe
3. **Abstand**: Sitze ca. 50-70cm von der Kamera entfernt
4. **Kalibrierung**: Bewege deine Augen langsam, um ein Gefühl für die Steuerung zu bekommen
5. **Ruhe**: Halte deinen Kopf möglichst still für beste Erkennung

## Fehlerbehebung

**Kamera wird nicht erkannt:**
- Überprüfe, ob die Kamera angeschlossen und aktiviert ist
- Schließe andere Programme, die die Kamera nutzen könnten

**Eye-Tracking ungenau:**
- Verbessere die Beleuchtung
- Positioniere dich näher/weiter von der Kamera
- Entferne Brillen oder trage Kontaktlinsen

**Performance-Probleme:**
- Schließe andere rechenintensive Programme
- Reduziere die Kamera-Auflösung im Code (eye_tracker.py Zeile 24-25)

## Lizenz

MIT License

## Danksagungen

- [MediaPipe](https://google.github.io/mediapipe/) für die Face Mesh Technologie
- [OpenCV](https://opencv.org/) für Computer Vision Tools
- [Pygame](https://www.pygame.org/) für die Game Engine