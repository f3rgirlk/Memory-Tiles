# Memory Tiles

Videojuego de memoria con piano hecho en Python con pygame.

## De que trata

El juego toca una secuencia de notas en un piano y el jugador tiene que repetirla en el mismo orden. En cada ronda la secuencia se hace mas larga. Cada tecla se ilumina cuando suena para que se sepa cual es.

- **Publico objetivo:** ninos de 5 a 8 anos.
- **Habilidad cognitiva:** memoria de trabajo auditiva (escuchar, retener y repetir una secuencia), ademas de atencion y reconocimiento de sonidos.

## Como se juega

1. Presiona **Comenzar** en el menu.
2. Escucha la secuencia de notas (las teclas se iluminan).
3. Repite la secuencia haciendo click en las teclas del piano.
4. Tienes **3 vidas** (las notas de colores de arriba). Si te equivocas pierdes una y se repite la secuencia.
5. Si pierdes las 3 vidas, sale la pantalla de "Perdiste" y puedes reintentar.

## Niveles

| Nivel | Velocidad | Notas nuevas por ronda | Se gana con |
|-------|-----------|------------------------|-------------|
| 1     | lenta     | 1                      | 6 notas     |
| 2     | media     | 1                      | 8 notas     |
| 3     | rapida    | 2                      | 12 notas    |

## Requisitos

- Python 3
- pygame

```
pip install pygame
```

## Como correrlo

Abre una terminal dentro de la carpeta del proyecto y ejecuta:

```
python memory_tiles.py
```

Las carpetas `imagenes` y `sonidos` tienen que estar junto a `memory_tiles.py`.

## Estructura

```
memory_tiles.py
imagenes/
sonidos/
requirements.txt
README.md
```

## Creditos

- **Codigo:** desarrollado con apoyo de Claude (IA de Anthropic).
- **Imagenes:** (escribe aqui de donde salieron)
- **Musica y sonidos:** (escribe aqui de donde salieron)
