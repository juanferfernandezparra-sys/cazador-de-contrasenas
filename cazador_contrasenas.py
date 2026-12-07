"""
Cazador de Contraseñas
------------------------------------------------
Curso: Programación 213023A_2204 - UNAD
Fase 5 - Entrega proyecto de software

Juego interactivo por consola. El jugador es un "Cazador de
Contraseñas" y en cada ronda elige entre dos modos:
    1) Generar: elige una longitud y el programa genera una contraseña
       completamente aleatoria.
    2) Escribir: el jugador escribe su propia contraseña.
En ambos casos el programa la valida. Si cumple todos los requisitos,
abre un cofre que da puntos; si no los cumple, se abre un cofre
maldito que resta puntos.

Requisitos de una contraseña válida:
    - Longitud definida por el usuario (mínimo 8 caracteres).
    - Al menos una mayúscula, una minúscula, un número y un
      carácter especial de la lista:  ¿¡?=)(/¨*+-%&$#!
    - Sin caracteres repetidos.

Estructura (Programación Orientada a Objetos):
    - Contraseña     : genera y valida contraseñas.
    - Cofre          : clase base abstracta de los cofres.
      CofreComun, CofreRaro, CofreLegendario, CofreMaldito : hijas
      que sobrescriben describir() (polimorfismo).
    - JuegoCazador   : controla el puntaje, las rondas y las excepciones.
    - Excepciones personalizadas para longitud inválida, datos no
      numéricos, contraseña incorrecta y opción inválida.

Autor: JUAN CAMILO FERNANDEZ PARRA - Ingeniería de TELECOMUNICACIONES - UNAD
"""

import random
import string
from abc import ABC, abstractmethod


# ==========================================================
# EXCEPCIONES PERSONALIZADAS
# ==========================================================
# Todas heredan de ErrorJuego, así se pueden capturar juntas con un
# solo except o por separado si se necesita un mensaje distinto.

class ErrorJuego(Exception):
    """Excepción base de todos los errores del juego."""


class LongitudInvalidaError(ErrorJuego):
    """La longitud pedida está fuera del rango permitido."""


class DatoNoNumericoError(ErrorJuego):
    """El usuario escribió algo que no es un número entero."""


class ContrasenaIncorrectaError(ErrorJuego):
    """La contraseña generada no cumple los requisitos."""

    def __init__(self, problemas):
        # 'problemas' es la lista de requisitos que no se cumplieron.
        self.problemas = problemas
        super().__init__("La contraseña no cumple: " + "; ".join(problemas))


class OpcionInvalidaError(ErrorJuego):
    """El usuario eligió una opción que no existe (por ejemplo, ni s ni n)."""


# ==========================================================
# CLASE Contraseña
# ==========================================================
# Se encarga de generar una contraseña aleatoria y de validarla.
class Contraseña:
    # Grupos de caracteres que se pueden usar.
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!"

    # Todos los caracteres posibles juntos (el "bolso" del que se sortea).
    TODOS = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    LONGITUD_MINIMA = 8
    # Como no se permiten caracteres repetidos, la longitud máxima es
    # la cantidad de caracteres distintos disponibles.
    LONGITUD_MAXIMA = len(TODOS)

    def __init__(self, longitud=None, texto=None):
        # Hay dos formas de crear una Contraseña:
        #   - con 'texto': el jugador escribió su propia contraseña.
        #   - con 'longitud': el programa la va a generar al azar.
        if texto is not None:
            self._valor = texto
            self._longitud = len(texto)
        else:
            # Se valida la longitud; si es inválida, se lanza la excepción.
            self.validar_longitud(longitud)
            self._longitud = longitud   # atributo privado (encapsulación)
            self._valor = ""            # aún no se ha generado nada

    @staticmethod
    def validar_longitud(longitud):
        """Lanza LongitudInvalidaError si la longitud no es aceptable."""
        if longitud < Contraseña.LONGITUD_MINIMA:
            raise LongitudInvalidaError(
                f"La longitud mínima es {Contraseña.LONGITUD_MINIMA} caracteres "
                f"(escribiste {longitud}).")
        if longitud > Contraseña.LONGITUD_MAXIMA:
            raise LongitudInvalidaError(
                f"La longitud máxima es {Contraseña.LONGITUD_MAXIMA} caracteres, "
                f"porque no se pueden repetir caracteres (escribiste {longitud}).")

    @property
    def valor(self):
        """Texto de la contraseña generada."""
        return self._valor

    @property
    def longitud(self):
        return self._longitud

    def generar(self):
        """
        Genera la contraseña completamente al azar. random.sample elige
        caracteres distintos y en orden impredecible, así que nunca
        repite uno. Como no se fuerza ningún grupo, a veces faltará
        alguno (por ejemplo, un número): ahí la contraseña es inválida.
        """
        caracteres = random.sample(self.TODOS, self._longitud)
        self._valor = "".join(caracteres)
        return self._valor

    def validar(self):
        """
        Revisa todos los requisitos. Si falla alguno lanza
        ContrasenaIncorrectaError con la lista de lo que faltó; si todo
        está bien devuelve True.
        """
        problemas = []
        if not self._valor:
            problemas.append("la contraseña está vacía o todavía no se ha generado")
        else:
            if len(self._valor) < self.LONGITUD_MINIMA:
                problemas.append(f"tiene menos de {self.LONGITUD_MINIMA} caracteres")
            if not any(c in self.MAYUSCULAS for c in self._valor):
                problemas.append("no tiene ninguna letra mayúscula")
            if not any(c in self.MINUSCULAS for c in self._valor):
                problemas.append("no tiene ninguna letra minúscula")
            if not any(c in self.NUMEROS for c in self._valor):
                problemas.append("no tiene ningún número")
            if not any(c in self.ESPECIALES for c in self._valor):
                problemas.append("no tiene ningún carácter especial")
            if len(set(self._valor)) != len(self._valor):
                problemas.append("tiene caracteres repetidos")
            # Validación estricta: solo se aceptan los caracteres permitidos.
            no_permitidos = sorted({c for c in self._valor if c not in self.TODOS})
            if no_permitidos:
                problemas.append("tiene caracteres no permitidos: "
                                 + " ".join(repr(c) for c in no_permitidos))

        if problemas:
            raise ContrasenaIncorrectaError(problemas)
        return True

    def calidad(self):
        """
        Clasifica la contraseña según su longitud (qué tan larga es).
        La calidad decide qué cofre se obtiene.
        """
        if self._longitud >= 14:
            return "alta"
        if self._longitud >= 10:
            return "media"
        return "basica"


# ==========================================================
# CLASES DE COFRES (herencia y polimorfismo)
# ==========================================================
# Cofre es la clase base. Define lo común (nombre y puntos) y obliga a
# cada cofre hijo a implementar describir().
class Cofre(ABC):
    NOMBRE = "Cofre"
    PUNTOS = 0

    @property
    def nombre(self):
        return self.NOMBRE

    @property
    def puntos(self):
        return self.PUNTOS

    def abrir(self):
        """Abrir un cofre devuelve los puntos que otorga (o resta)."""
        return self.PUNTOS

    @abstractmethod
    def describir(self):
        """Texto que se muestra al abrir el cofre (cada hijo el suyo)."""

    # Probabilidad de cada cofre según la calidad de la contraseña
    # (orden: común, raro, legendario).
    PESOS = {
        "basica": (70, 25, 5),
        "media": (40, 45, 15),
        "alta": (20, 40, 40),
    }

    @staticmethod
    def por_calidad(calidad):
        """Modo 'escribir': el cofre depende solo de qué tan larga es la contraseña."""
        return {"basica": CofreComun, "media": CofreRaro, "alta": CofreLegendario}[calidad]()

    @staticmethod
    def abrir_aleatorio(calidad):
        """Elige al azar un cofre positivo; mejor calidad, mejores chances."""
        clases = (CofreComun, CofreRaro, CofreLegendario)
        elegida = random.choices(clases, weights=Cofre.PESOS[calidad], k=1)[0]
        return elegida()


class CofreComun(Cofre):
    NOMBRE = "Cofre Común"
    PUNTOS = 10

    def describir(self):
        return "Un cofre de madera sencilla. Dentro hay unas cuantas monedas."


class CofreRaro(Cofre):
    NOMBRE = "Cofre Raro"
    PUNTOS = 25

    def describir(self):
        return "Un cofre de plata que brilla. Dentro hay joyas y monedas."


class CofreLegendario(Cofre):
    NOMBRE = "Cofre Legendario"
    PUNTOS = 50

    def describir(self):
        return "¡Un cofre dorado de leyenda! Dentro hay un tesoro enorme."


class CofreMaldito(Cofre):
    NOMBRE = "Cofre Maldito"
    PUNTOS = -20

    def describir(self):
        return "Un cofre oscuro y frío... la maldición te quita puntos."


# ==========================================================
# CLASE JuegoCazador
# ==========================================================
# Controla el flujo del juego: pide los datos, juega las rondas, lleva
# el puntaje y maneja las excepciones sin que el programa se caiga.
class JuegoCazador:
    def __init__(self):
        self._puntaje = 0
        self._rondas = 0
        # Cuántos cofres de cada tipo se han abierto.
        self._conteo = {"Cofre Común": 0, "Cofre Raro": 0,
                        "Cofre Legendario": 0, "Cofre Maldito": 0}

    @property
    def puntaje(self):
        return self._puntaje

    @property
    def rondas(self):
        return self._rondas

    # ---------------- Entrada de datos ----------------

    def _pedir_longitud(self):
        """
        Pide la longitud hasta que el usuario escriba un valor válido.
        Convierte los errores de Python en excepciones propias del juego.
        """
        while True:
            texto = input(f"\nLongitud de la contraseña "
                          f"({Contraseña.LONGITUD_MINIMA} a {Contraseña.LONGITUD_MAXIMA}): ").strip()
            try:
                try:
                    longitud = int(texto)
                except ValueError as error:
                    # Encadenamiento: "from error" conserva el error original.
                    raise DatoNoNumericoError(
                        f"'{texto}' no es un número entero.") from error
                Contraseña.validar_longitud(longitud)
            except ErrorJuego as error:
                print(f"  [Error] {error} Intenta de nuevo.")
            else:
                return longitud   # solo llega aquí si no hubo ningún error

    def _pedir_modo(self):
        """Pregunta cómo se quiere jugar la ronda: 1 = generar, 2 = escribir."""
        print("\n¿Cómo quieres jugar esta ronda?")
        print("  1) Generar una contraseña aleatoria (tú eliges la longitud)")
        print("  2) Escribir mi propia contraseña")
        while True:
            opcion = input("Elige 1 o 2: ").strip()
            try:
                if opcion not in ("1", "2"):
                    raise OpcionInvalidaError(
                        f"'{opcion}' no es una opción. Escribe 1 o 2.")
            except OpcionInvalidaError as error:
                print(f"  [Error] {error}")
            else:
                return opcion

    def _preguntar_continuar(self):
        """Pregunta si quiere seguir jugando. Acepta solo s o n."""
        while True:
            respuesta = input("\n¿Quieres seguir cazando? (s/n): ").strip().lower()
            try:
                if respuesta not in ("s", "n"):
                    raise OpcionInvalidaError(
                        f"'{respuesta}' no es una opción. Escribe s o n.")
            except OpcionInvalidaError as error:
                print(f"  [Error] {error}")
            else:
                return respuesta == "s"

    # ---------------- Una ronda ----------------

    def jugar_ronda(self):
        """Genera una contraseña, la valida y abre el cofre que corresponda."""
        modo = self._pedir_modo()
        if modo == "1":
            # Modo generar: el programa crea la contraseña al azar.
            longitud = self._pedir_longitud()
            contraseña = Contraseña(longitud)
            contraseña.generar()
            print(f"\nContraseña generada: {contraseña.valor}")
        else:
            # Modo escribir: el jugador escribe la contraseña.
            texto = input("\nEscribe tu contraseña: ").strip()
            contraseña = Contraseña(texto=texto)
            print(f"\nContraseña escrita: {contraseña.valor}")

        try:
            contraseña.validar()
        except ContrasenaIncorrectaError as error:
            # Contraseña inválida: cofre maldito, resta puntos.
            print("Contraseña INVÁLIDA. Problemas encontrados:")
            for problema in error.problemas:
                print(f"  - {problema}")
            cofre = CofreMaldito()
        else:
            # Contraseña válida: cofre aleatorio con puntos positivos.
            print(f"Contraseña VÁLIDA ({contraseña.longitud} caracteres, "
                  f"calidad {contraseña.calidad()}).")
            if modo == "1":
                # Generada: cofre al azar (mejor calidad = mejores probabilidades).
                cofre = Cofre.abrir_aleatorio(contraseña.calidad())
            else:
                # Escrita: el cofre depende de qué tan larga es la contraseña.
                cofre = Cofre.por_calidad(contraseña.calidad())
        finally:
            # Se ejecuta siempre: la ronda cuenta aunque haya salido mal.
            self._rondas += 1

        puntos = cofre.abrir()
        self._puntaje += puntos
        self._conteo[cofre.nombre] += 1

        print(f"\nAbres un {cofre.nombre}: {cofre.describir()}")
        signo = "+" if puntos > 0 else ""
        print(f"Puntos de esta ronda: {signo}{puntos}")
        print(f"PUNTAJE ACUMULADO: {self._puntaje}")

    # ---------------- Flujo general ----------------

    def mostrar_resumen(self):
        print("\n" + "=" * 46)
        print("          RESUMEN DE LA PARTIDA")
        print("=" * 46)
        print(f"Rondas jugadas: {self._rondas}")
        for nombre, cantidad in self._conteo.items():
            print(f"  {nombre}: {cantidad}")
        print(f"PUNTAJE FINAL: {self._puntaje}")
        print("=" * 46)

    def iniciar(self):
        print("=" * 46)
        print("       CAZADOR DE CONTRASEÑAS")
        print("=" * 46)
        print("Genera o escribe contraseñas para abrir cofres y sumar puntos.")
        print("Si la contraseña no cumple los requisitos, ¡cofre maldito!")
        print(f"Caracteres especiales usados: {Contraseña.ESPECIALES}")

        seguir = True
        while seguir:
            try:
                self.jugar_ronda()
            except ErrorJuego as error:
                # Red de seguridad: cualquier error del juego se muestra y sigue.
                print(f"  [Error inesperado del juego] {error}")
            except (KeyboardInterrupt, EOFError):
                print("\n\nJuego interrumpido por el usuario.")
                break
            seguir = self._preguntar_continuar()

        self.mostrar_resumen()
        print("¡Gracias por jugar, cazador!")


# ==========================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ==========================================================
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()
