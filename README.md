# Taller de Encapsulación en Python

## Descripción General

Este trabajo reúne un total de **59 ejercicios prácticos** desarrollados en Python con el objetivo de comprender y aplicar los conceptos fundamentales dentro de la Programación Orientada a Objetos (POO).

A lo largo de los ejercicios se implementan atributos privados y protegidos, getters, setters, propiedades, métodos privados y herencia, siguiendo las buenas prácticas recomendadas en Python.

Cada ejercicio se encuentra en un archivo independiente y contiene comentarios explicativos para facilitar la comprensión del código.

## Diseño de Clases

El diseño de clases consiste en crear estructuras que representen objetos del mundo real dentro de un programa. Una clase define los atributos (datos) y métodos (acciones) que tendrán sus objetos.

Un buen diseño de clases permite organizar mejor el código, reutilizar funcionalidades y facilitar el mantenimiento de los programas.

Por ejemplo, una clase `Persona` puede tener atributos como nombre y edad, y métodos como saludar o mostrar información.

---

## Encapsulación

La encapsulación es uno de los principios fundamentales de la Programación Orientada a Objetos. Su objetivo es proteger los datos internos de una clase y controlar la forma en que estos son accedidos o modificados.

En Python, la encapsulación se puede implementar mediante:

- Atributos protegidos (`_atributo`).
- Atributos privados (`__atributo`).
- Getters y setters.
- Propiedades (`@property`).
- Métodos privados.

Gracias a la encapsulación, se evita que los datos sean modificados de forma incorrecta desde el exterior de la clase, mejorando la seguridad, organización y mantenibilidad del código.

# Diseño de Clases – Concepto Teórico de Clase y Objeto

En esta sección se desarrollaron diferentes ejemplos para comprender los fundamentos de la Programación Orientada a Objetos (POO) en Python.

Se trabajó con conceptos básicos como:

- Definición de clases y objetos.
- Creación de atributos y métodos.
- Uso de constructores mediante `__init__`.
- Diferencia entre atributos de instancia y atributos de clase.
- Creación de múltiples objetos a partir de una misma clase.
- Modificación y acceso a atributos.
- Uso de métodos de instancia, métodos de clase y métodos estáticos.
- Aplicación de validaciones dentro de las clases.
- Implementación de propiedades para controlar el acceso a los datos.
- Uso de atributos privados para mejorar la encapsulación.
- Creación de métodos especiales como `__str__`, `__repr__`, `__getattr__` y `__setattr__`.

Los ejercicios fueron diseñados de forma progresiva, comenzando con clases simples y avanzando hacia ejemplos más completos que simulan situaciones reales como bibliotecas, cuentas bancarias, calculadoras, productos y figuras geométricas.

Cada archivo contiene comentarios explicativos que permiten comprender el funcionamiento interno del código, facilitando el aprendizaje de los principios fundamentales de la Programación Orientada a Objetos en Python.

## Concepto teórico de clases y objetos

Las clases son estructuras que permiten crear objetos con características y comportamientos definidos. Un objeto es una instancia de una clase que posee atributos (datos) y métodos (acciones).

A lo largo de los ejercicios se trabajó con:

- Creación de clases básicas.
- Instanciación de objetos.
- Uso de constructores (`__init__`).
- Definición y acceso a atributos.
- Métodos de instancia.
- Métodos de clase y métodos estáticos.
- Atributos de instancia y atributos de clase.
- Métodos especiales como `__str__`, `__getattr__` y `__setattr__`.
- Creación de objetos con diferentes valores y comportamientos.

Estos ejercicios permitieron comprender cómo modelar entidades del mundo real utilizando objetos y clases en Python.

---

## Taller Clases y Objetos en Python

En el taller se implementó una clase `Libro` para simular el funcionamiento básico de una biblioteca.

### La clase contiene:

#### Atributos:

- `titulo`
- `autor`
- `paginas`
- `disponible`

#### Métodos:

- `prestar()`
- `devolver()`
- `informacion()`

El ejercicio permitió aplicar:

- Constructores.
- Creación de objetos.
- Uso de atributos.
- Métodos de instancia.
- Modificación del estado interno de los objetos.
- Organización del código orientado a objetos.

---

## Taller de Encapsulación

En este taller se profundizó en el concepto de encapsulación, uno de los pilares de la Programación Orientada a Objetos.

### Se trabajó con:

- Atributos protegidos (`_atributo`).
- Atributos privados (`__atributo`).
- Métodos privados.
- Getters y setters.
- Propiedades mediante `@property`.
- Validación de datos.
- Protección de información interna de los objetos.

La encapsulación permitió controlar el acceso a los datos y garantizar que los objetos mantuvieran un estado válido durante su utilización.

# capturas de consola

## concepto teorico de clase y objeto

![ejercicios replicados](capturas/CT_1,2,3,4,5,6,7,8,9,10.png)
![ejercicios replicados](capturas/CT_11,12,13,14,15,16,17,18,19,20.png)
![ejercicios replicados](capturas/CT_21,22,23,24,25,26,27,28,29.png)

## encapsulamiento

![ejercicios replicados](capturas/E_1,2,3,4,5,6,7,8,9,10.png)
![ejercicios replicados](capturas/E_11,12,13,14,15,16,17,18,19,20.png)
![ejercicios replicados](capturas/E_21,22,23,24,25,26,27,28,29.png)

# proyecto de clase - sistema de prestamos de equipos

Este proyecto integró los conceptos aprendidos durante el estudio de Programación Orientada a Objetos mediante el desarrollo de un sistema para gestionar el préstamo de equipos tecnológicos.

### Objetivo del proyecto

Diseñar una aplicación capaz de administrar equipos disponibles para préstamo, controlar su disponibilidad y registrar las operaciones realizadas por los usuarios.

### Conceptos aplicados

Durante el desarrollo del proyecto se utilizaron varios principios fundamentales de la POO:

- Creación de clases personalizadas.
- Instanciación de objetos.
- Uso de constructores.
- Atributos de instancia.
- Métodos para gestionar comportamientos.
- Encapsulación de información.
- Validación de datos.
- Organización modular del código.
- Control del estado de los objetos.

El sistema fue estructurado utilizando clases que representan los elementos principales del problema. Cada objeto almacena información específica y dispone de métodos que permiten realizar operaciones como préstamos, devoluciones y consultas de estado.

La implementación orientada a objetos permitió:

- Reutilizar código.
- Mejorar la organización del proyecto.
- Facilitar el mantenimiento.
- Simular situaciones reales de gestión de equipos.
- Mantener la integridad de los datos mediante validaciones.

![reto](capturas/prestamos_equipos.png)
![reto](capturas/1.png)
![reto](capturas/2.png)
![reto](capturas/3.png)
![reto](capturas/4.png)
![reto](capturas/5.png)
![reto](capturas/4.2.png)

# taller clases y objetos en python

En el taller se implementó una clase `Libro` para simular el funcionamiento básico de una biblioteca.

### La clase contiene:

#### Atributos:
- `titulo`
- `autor`
- `paginas`
- `disponible`

#### Métodos:
- `prestar()`
- `devolver()`
- `informacion()`

El ejercicio permitió aplicar:

- Constructores.
- Creación de objetos.
- Uso de atributos.
- Métodos de instancia.
- Modificación del estado interno de los objetos.
- Organización del código orientado a objetos.

![ejercicio](capturas/clases_objetos.png)
![ejercicio](capturas/clases_objetos.2.png)

# taller de encapsulamiento

En este taller se profundizó en el concepto de encapsulación, uno de los pilares de la Programación Orientada a Objetos.

### Se trabajó con:

- Atributos protegidos (`_atributo`).
- Atributos privados (`__atributo`).
- Métodos privados.
- Getters y setters.
- Propiedades mediante `@property`.
- Validación de datos.
- Protección de información interna de los objetos.

La encapsulación permitió controlar el acceso a los datos y garantizar que los objetos mantuvieran un estado válido durante su utilización.

![ejercicio](capturas/Encapsulamiento.png)

# Reflexión personal

Durante el desarrollo de este trabajo aprendí a utilizar correctamente los principios básicos de la Programación Orientada a Objetos en Python. Comprendí la diferencia entre clases y objetos, la importancia de los constructores y la forma en que los métodos permiten definir comportamientos específicos para cada objeto.

Uno de los aspectos más importantes fue entender la encapsulación, ya que permite proteger los datos internos y controlar cómo se accede o modifica la información. También aprendí a utilizar propiedades, métodos especiales y diferentes tipos de atributos para crear programas más organizados y seguros.

El principal reto fue comprender cuándo utilizar atributos públicos, protegidos o privados, así como implementar correctamente getters, setters y propiedades. Sin embargo, mediante la práctica constante con los ejercicios y talleres, logré fortalecer mis conocimientos sobre Programación Orientada a Objetos y mejorar la organización de mis programas en Python.

## Socialización

[video](https://youtu.be/XUPt3fJaq7Y)
