# Pomodoro CLI

Temporizador Pomodoro para la terminal. Alterna bloques de trabajo y descanso con barra de progreso, colores y notificaciones de escritorio.

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
python pomodoro.py
```

Presiona **Enter** para iniciar cada sesión. Usa **Ctrl+C** en cualquier momento para salir.

## Configuración

Edita las constantes al inicio de `pomodoro.py`:

| Variable | Valor por defecto | Descripción |
|---|---|---|
| `WORK_MINUTES` | 25 | Duración del bloque de trabajo |
| `SHORT_BREAK_MINUTES` | 5 | Duración del descanso corto |
| `LONG_BREAK_MINUTES` | 15 | Duración del descanso largo |
| `SESSIONS_BEFORE_LONG` | 4 | Sesiones antes del descanso largo |

## Dependencias

- [`colorama`](https://pypi.org/project/colorama/) — colores en la terminal
- [`plyer`](https://pypi.org/project/plyer/) — notificaciones de escritorio (opcional)
