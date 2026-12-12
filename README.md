# ITLA Assistant Bot

Chatbot en Python orientado a responder preguntas frecuentes sobre el Instituto Tecnológico de Las Américas (ITLA), utilizando coincidencia de palabras clave y cálculo de probabilidad de intención.

## Estructura del proyecto

- `main.py`: núcleo del chatbot (`get_response`, `message_probability`, `check_all_messages`).
- `preguntas_itla.py`: base de conocimiento separada con preguntas, variantes de palabras clave y respuestas sobre el ITLA (admisiones, carreras, ubicación, horarios, becas, costos, educación continua, transporte, contacto y calendario).

## Uso

```bash
python main.py
```

Escribe tu pregunta en la consola o escribe `salir` para finalizar.
