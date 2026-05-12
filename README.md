# Manejo de Excepciones en Python

## Explicación del manejo de excepciones implementado

En este proyecto se implementaron los siguientes conceptos de manejo de excepciones:

### try - except

Permite capturar errores durante la ejecución del programa sin que este se detenga abruptamente.
Se usaron excepciones específicas como `ValueError`, `ZeroDivisionError`, `FileNotFoundError`,
`PermissionError`, `TypeError`, `IndexError`, `KeyError`, `AttributeError`, `NameError`,
`ImportError` y `OverflowError`.

### else

Se ejecuta únicamente cuando no ocurre ninguna excepción en el bloque `try`.
Se usó para separar el código que podría fallar del código que depende de su éxito.

### finally

Se ejecuta siempre, independientemente de si ocurrió una excepción o no.
Se usó para mostrar mensajes de finalización y cerrar archivos correctamente.

### raise

Permite lanzar excepciones de forma deliberada cuando se detecta una condición de error.
Se usó para validar parámetros y comunicar errores específicos.

### Excepciones personalizadas

Se creó la clase `SaldoInsuficienteError` que hereda de `Exception` para manejar
errores específicos de la aplicación con información detallada.

## Capturas de ejecución

![ejemplos](imagenes/ejecuciones_ejemplos01,02,03,04,05,06,07,08,09,10.png)

![ejemplos](imagenes/ejecuciones_ejemplos11,12,13,14,15,16,17,18,19,20.png)

![ejemplos](imagenes/ejecuciones_ejemplos21,22,23,24,25,26,27,28,29,30.png)

![ejemplos](imagenes/ejecuciones_ejemplos31,32,33,34.png)

### Reto - dividir_numeros()

![reto](imagenes/reto_resultado1.png)

![reto](imagenes/reto_resultado2.png)

![reto](imagenes/reto_resultado3.png)

## Reflexión sobre la importancia de prevenir errores en programas

Prevenir y manejar errores en un programa es tan importante como escribir la lógica principal del mismo. Un programa que no maneja errores puede fallar de forma inesperada ante cualquier entrada incorrecta del usuario o situación imprevista, generando una mala experiencia y pérdida de datos.

A través de este proyecto aprendí que el manejo de excepciones no solo evita que el programa se caiga, sino que también permite comunicar claramente al usuario qué salió mal y cómo puede solucionarlo. Esto hace que el software sea más confiable y profesional.

En el mundo real, los errores son inevitables. Por eso, un buen programador debe anticiparse a ellos y escribir código que responda de manera elegante ante cualquier situación inesperada.
