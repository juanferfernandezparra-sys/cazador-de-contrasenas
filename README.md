# Cazador de Contraseñas

Juego por consola desarrollado en Python con programación orientada a objetos. Proyecto de la Fase 5 del curso Programación - UNAD.

## ¿De qué trata?

El jugador es un cazador de contraseñas. En cada ronda elige entre dos modos:

1. **Generar:** escribe la longitud (8 a 78) y el programa crea una contraseña aleatoria.
2. **Escribir:** el jugador teclea su propia contraseña.

El programa la valida. Si es válida abre un cofre con puntos; si no, abre el Cofre Maldito, que resta puntos.

## Requisitos de la contraseña

- Mínimo 8 caracteres
- Al menos una mayúscula, una minúscula, un número y un carácter especial de la lista `¿¡?=)(/¨*+-%&$#!`
- Sin caracteres repetidos

## Cofres

| Cofre | Puntos |
|---|---|
| Común | +10 |
| Raro | +25 |
| Legendario | +50 |
| Maldito | -20 |

En el modo escribir, el cofre depende de la longitud de la contraseña: 8 a 9 caracteres es Común, 10 a 13 es Raro y 14 o más es Legendario. En el modo generar, el cofre sale al azar y es más probable uno mejor con contraseñas largas.

## Estructura

- `Contraseña`: genera y valida contraseñas
- `Cofre` y sus hijos (`CofreComun`, `CofreRaro`, `CofreLegendario`, `CofreMaldito`): herencia y polimorfismo
- `JuegoCazador`: puntaje, rondas y manejo de excepciones
- Excepciones personalizadas: `ErrorJuego` y sus clases hijas

## Cómo ejecutarlo

Necesitas Python 3.10 o superior.

```
python cazador_contrasenas.py
```

## Autor

Juan Camilo Fernández Parra - UNAD
