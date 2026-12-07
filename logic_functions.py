import pygame
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

from images_and_constants import *
from bactracking import *


# =====================================================================================
#   Funciones de archivos
# =====================================================================================

"""
E: path (string)
S: matriz (lista)
Convierte un txt en una matriz
"""
def txt_a_matriz(path):
    try:
        with open(path, "r") as archivo:            # Leer archivo
            nueva_matriz = []
            for linea in archivo:                   # Leer linea por linea
                linea = linea.strip()               # Cortar espacios vacios del final
                if linea != "":                     # Si la linea tiene texto
                    fila = list(linea)
                    nueva_matriz.append(fila)
        return nueva_matriz
    except:
        return


"""
E: matriz (lista), path (string)
Guarda un mapa como archivo .txt en el disco duro
"""
def matriz_a_txt(matriz, path):
    try:
        with open(path, "w") as archivo:
            for i in range(len(matriz)):
                linea = ""
                for j in range(len(matriz[i])):
                    linea += str(matriz[i][j])
                archivo.write(linea + "\n")         # Escribe la linea y pasa a la siguiente
    except:
        return


# =====================================================================================
#   Funciones del mapa
# =====================================================================================

# Abre un dialogo para elegir un archivo .txt y lo carga como mapa
def change_map():
    path = filedialog.askopenfilename(
        title="Select a map",
        initialdir="maps",
        filetypes=[("maps", "*.txt")])
    if path:
        mapa = txt_a_matriz(path)
        #if not validate_map(mapa):
        #    return
        return mapa


# Pide ancho y largo al usuario y crea un mapa vacio
def create_empty_map():

    # Preguntar medidas
    width  = tk.simpledialog.askstring("Information required", "New map's width (5-20):")
    height = tk.simpledialog.askstring("Information required", "New map's height (5-20):")

    try:                                            # Probar que sean numeros, si es float lo redondea
        width  = int(width)
        height = int(height)
    except:
        messagebox.showerror("Error1", "You must digit a number")
        return

    if not (5 <= width <= 20 and 5 <= height <= 20):   # Probar que las medidas esten entre 5 y 20
        messagebox.showerror("Error!", "You must digit a number between 5 and 20")
        return

    empty_map = []
    for i in range(int(height)):
        empty_map += [["#"] * int(width)]

    return empty_map


# Valida el mapa, pide nombre y lo guarda en la carpeta maps
def save_map(mapa):
    if not validate_map(mapa):
        return

    name = tk.simpledialog.askstring("Information required", "New map's name (without \".txt\"):")

    if not name:
        messagebox.showerror("Error!", "You must enter a name")
        return

    path = f"maps\\{name}.txt"

    matriz_a_txt(mapa, path)
    messagebox.showinfo("success!", "Map saved succesfully")


# Retorna True si el mapa cumple todas las reglas del juego
def validate_map(mapa):
    if not mapa:
        return False

    entrances = 0
    treasures = 0
    exits     = 0
    height    = 0
    widht     = len(mapa[0])

    for i in range(len(mapa)):

        height += 1

        if len(mapa[i]) != widht:                  # Si es una matriz irregular
            messagebox.showerror("Error!", "The map must be regular")
            return False

        for j in range(len(mapa[i])):
            cell = mapa[i][j]
            if cell == ENTRANCE:
                entrances += 1
            elif cell == TREASURE:
                treasures += 1
            elif cell == EXIT:
                exits += 1
            elif cell not in [".", "T", "#", "E", "S", "X"]:
                messagebox.showerror("Error!", "The map contain an inexistent symbol")
                return False

    if entrances != 1:
        messagebox.showerror("Error!", "The map must have one and only one entrance")
        return False
    if treasures < 1:
        messagebox.showerror("Error!", "The map must have at least one treasure")
        return False
        #TODO ask if it is necessary an entrance to the teacher

    return True


# =====================================================================================
#   Dibujar el mapa
# =====================================================================================

#TODO change it for images
# Dibuja cada celda del mapa con un color segun su tipo
def update_map(surface, current_map):
    surface.fill((0, 0, 0))                        # Fill el mapa de negro
    for i in range(len(current_map)):
        for j in range(len(current_map[i])):

            cell = current_map[i][j]               # Celda a dibujar

            if cell == ENTRANCE:
                image = entrada_img
            elif cell == PATH:
                image = path_img
            elif cell == WALL:
                image = wall_img
            elif cell == TRAP:
                image = trap_img
            elif cell == EXIT:
                image = salida_img
            elif cell == TREASURE:
                image = treasure_img
            elif cell == TREASURE_VISITED:
                image = treasure_img
            else:
                continue

            surface.blit(image, (j * CELL_SIZE, i * CELL_SIZE))
            

# Si el click esta dentro del surface del mapa, cambia la celda por new_cell,
# llama la actualizacion del mapa y retorna la matriz actualizada
def change_block(surface, current_map, new_cell):
    pos_x, pos_y = pygame.mouse.get_pos()          # Obtener posicion general en la pantalla

    map_pos_x = pos_x - SCREEN_HEIGTH - CELL_SIZE  # Traducir la posicion a terminos del surface del mapa
    map_pos_y = pos_y - CELL_SIZE

    col = map_pos_x // CELL_SIZE
    row = map_pos_y // CELL_SIZE

    if 0 <= row < len(current_map) and 0 <= col < len(current_map[0]):  # Si el mouse esta dentro del mapa
        current_map[row][col] = new_cell
        update_map(surface, current_map)            # Dibujar el mapa actualizado

    return current_map                             # Retornar el mapa para cambiar la variable global


# =====================================================================================
#   Dibujar el mapa de pasos
# =====================================================================================

#TODO change it for images
# Dibuja el rastro del recorrido, el color cambia segun cuantas veces se paso por la celda
def update_map_of_steps(surface, map_of_steps):

    for i in range(len(map_of_steps)):
        for j in range(len(map_of_steps[i])):

            cell  = map_of_steps[i][j]             # Celda a dibujar
            image = None

            if cell == 1:
                image = path1_img
            elif cell == 2:
                image = path2_img
            elif cell == 3:
                image = path3_img
            elif cell == 4:
                image = path4_img
            elif cell == 5:
                image = path5_img
            elif cell == 6:
                image = path5_img
            elif cell == 7:
                image = path5_img
            elif cell == 8:
                image = path5_img
            elif cell == 9:
                image = path5_img
            elif cell == 10:
                image = path5_img

            if image:
                surface.blit(image, (j * CELL_SIZE, i * CELL_SIZE))


# =====================================================================================
#   Soporte para backtracking
# =====================================================================================

# Busca y retorna la posicion (fila, columna) de la entrada del mapa
def find_entrance(mapa):
    for i in range(len(mapa)):
        for j in range(len(mapa[i])):
            if mapa[i][j] == "E":
                return i, j
    return None


# Cuenta y retorna cuantos tesoros hay en el mapa
def how_many_treasures(mapa):
    counter = 0
    for i in range(len(mapa)):
        for j in range(len(mapa[i])):
            if mapa[i][j] == "T":
                counter += 1
    return counter


# =====================================================================================
#   Resultados
# =====================================================================================

# Retorna True si hay pasos registrados (si el personaje recorrio algo)
def is_result(map_of_steps):
    for i in range(len(map_of_steps)):
        for j in range(len(map_of_steps[i])):
            if map_of_steps[i][j] not in ("#", 0):
                return True
    return False


# Convierte una matriz en un string legible, una fila por linea
def matrix_to_string(matrix):
    string = ""
    for i in range(len(matrix)):
        row = ""
        for j in range(len(matrix[i])):
            row += str(matrix[i][j])
        string += row + "\n"
    return string


# Guarda un archivo .txt con el resumen del resultado de la busqueda
def save_result(search_mode, original_map, map_of_steps, total_treasures, found_treasures, found_treasures_pos):

    if not is_result(map_of_steps):                # Si no hay nada que guardar
        messagebox.showerror("Error!", "There are no results to save")
        return

    name = tk.simpledialog.askstring("Information required", "New results's name (without \".txt\"):")

    if not name:
        messagebox.showerror("Error!", "You must enter a name")
        return

    # Asignar variables para el string
    modo_busqueda                  = search_mode
    mapa_original                  = matrix_to_string(original_map)
    mapa_pasos                     = matrix_to_string(map_of_steps)
    tesoros_totales                = total_treasures
    tesoros_encontrados            = found_treasures
    posiciones_tesoros_encontrados = found_treasures_pos

    # Determinar resultado en texto
    if modo_busqueda == "search one":
        if tesoros_encontrados >= 1:
            resultado = "The first treasure was found succesfully"
        else:
            resultado = "No treasure was accesible"
    elif modo_busqueda == "search all":
        if tesoros_encontrados == total_treasures:
            resultado = f"All {tesoros_totales} were found succesfully"
        elif tesoros_encontrados > 0:
            resultado = f"Only {tesoros_encontrados} out of {tesoros_totales} were found"
        else:
            resultado = "No treasure was accesible"

    # Armar string con toda la informacion
    string  = f"Exploradores del Laberinto Perdido\n"
    string += f"Titulo de busqueda: {name}\n\nTipo de busqueda: {modo_busqueda}\n\n"
    string += f"Mapa original:\n{mapa_original}\n\n"
    string += f"Mapa de pasos:\n{mapa_pasos}\n\n"
    string += f"Tesoros_totales: {tesoros_totales}\n"
    string += f"Tesoros_encontrados: {tesoros_encontrados}\n\n"
    string += f"Posiciones de tesoros encontrados:\n{posiciones_tesoros_encontrados}\n\n"
    string += f"Resultados: \n{resultado}"

    # Guardar string en txt
    path = f"results\\{name}.txt"
    try:
        with open(path, "w") as archivo:
            archivo.write(string)
        messagebox.showinfo("success!", "Results saved succesfully")
    except:
        return


# =====================================================================================
#   Zona de mensajes
# =====================================================================================

# Retorna el mensaje correspondiente al estado actual de la aplicacion
def select_message(message_mode, treasure_pos, total_treasures, treasures_found):
    if message_mode == 1:
        return "Welcome! You can press the search button to start the treasure hunt!"
    elif message_mode == 2:
        return "You can create your map from zero or import an existing one, sounds fun doesn't it?"
    elif message_mode == 3:
        return "Searching treasures... this may take a while."
    elif message_mode == 4:
        return f"Treasure found succesfully! It was found at coordinates{treasure_pos[0]}. What a piece of cake!"
    elif message_mode == 5:
        return f"None treasure was found. Excuse my incompetence :("
    elif message_mode == 6:
        treasure_pos_str = str(treasure_pos)
        return f"YAYYYYYYYYY! All {total_treasures} were found. Super cool isn't it?                                   Treasure positions: {treasure_pos_str}"
    elif message_mode == 7:
        return f"Emmm... only {treasures_found} out of {total_treasures} were found... Sorry, I have no excuses :("
    elif message_mode == 8:
        return f"Not even one treasure was found... Who is more helpless, me or the creator of this map?"


# Dibuja texto con saltos de linea automaticos cuando supera max_width
def draw_multiline(surface, font, text, color, x, y, max_width, line_height=20):
    words        = text.split(" ")
    lines        = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= max_width:   # Si la linea cabe dentro del ancho maximo
            current_line = test_line
        else:
            lines.append(current_line)             # Guardar linea y empezar una nueva
            current_line = word + " "
    lines.append(current_line)

    for i, line in enumerate(lines):
        line_surf = font.render(line, True, color)
        surface.blit(line_surf, (x, y + i * line_height))