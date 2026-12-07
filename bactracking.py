# =====================================================================================================================
#   BACKTRACKING
# =====================================================================================================================


# -------------------------------------------------------
#   Funciones auxiliares
# -------------------------------------------------------

def is_number(value):
    """Retorna True si value es convertible a entero."""
    try:
        int(value)
        return True
    except:
        return False


def cell_value(mapa, row, col):
    """
    Retorna el valor de una celda del mapa de forma segura.
    Retorna None si la posicion es invalida o esta fuera del mapa.
    """
    if row < 0 or col < 0:
        return None
    try:
        return mapa[row][col]
    except:
        return None


def map_to_path_map(mapa):
    """
    Convierte el mapa original en un mapa de pasos.
    Celdas transitables (., E, S, T) se inicializan en 0.
    Paredes (#) se marcan con "#".
    """
    path_map = []
    for i in range(len(mapa)):
        row = []
        for j in range(len(mapa[i])):
            if mapa[i][j] in [".", "E", "S", "T"]:
                row.append(0)
            else:
                row.append("#")
        path_map.append(row)
    return path_map


def which_path_is_best(row, col, path_map):
    """
    Determina la mejor direccion a tomar desde (row, col).
    Elige la celda vecina transitable con el menor numero de visitas.
    Direcciones evaluadas en orden: arriba, derecha, abajo, izquierda.
    Retorna: "up" | "right" | "down" | "left" | None si no hay movimiento posible.
    """
    current = cell_value(path_map, row, col)

    if not is_number(current):
        return None  # Parado en una pared, no puede moverse

    best_path    = None
    lowest_number = 999

    # Obtener valor de cada vecino
    up_cell    = cell_value(path_map, row - 1, col)
    right_cell = cell_value(path_map, row, col + 1)
    down_cell  = cell_value(path_map, row + 1, col)
    left_cell  = cell_value(path_map, row, col - 1)

    # Elegir la direccion con menos visitas
    if is_number(up_cell) and up_cell < lowest_number:
        lowest_number = up_cell
        best_path = "up"

    if is_number(right_cell) and right_cell < lowest_number:
        lowest_number = right_cell
        best_path = "right"

    if is_number(down_cell) and down_cell < lowest_number:
        lowest_number = down_cell
        best_path = "down"

    if is_number(left_cell) and left_cell < lowest_number:
        lowest_number = left_cell
        best_path = "left"

    return best_path


# -------------------------------------------------------
#   Buscar el primer tesoro
# -------------------------------------------------------

def search_first_treasure(mapa, row, col):
    """
    Punto de entrada para la busqueda del primer tesoro.
    Inicializa el mapa de pasos y llama a la funcion recursiva.
    E: mapa (lista), row/col (int) — posicion de la entrada
    S: (list_of_steps, treasures_found, treasures_pos)
    """
    path_map = map_to_path_map(mapa)
    return search_first_treasure_aux(mapa, row, col, path_map)


def search_first_treasure_aux(mapa, row, col, path_map, t_counter=0, t_pos=None):
    """
    Busqueda recursiva del primer tesoro usando backtracking.
    Se detiene al encontrar el primer tesoro o al repetir una celda 10 veces.
    E: mapa, path_map (listas), row/col (int),
       t_counter (int) — tesoros encontrados,
       t_pos (lista) — posiciones de tesoros encontrados
    S: (list_of_steps, t_counter, t_pos)
    """
    if t_pos is None:   # Evitar acumulacion entre llamadas
        t_pos = []

    if mapa[row][col] == "T":   # Caso base: se encontro un tesoro
        t_counter += 1
        t_pos += [(row, col)]
        path_map[row][col] += 1
        return [(row, col)], t_counter, t_pos

    elif mapa[row][col] == "T" or path_map[row][col] == 10:    # Caso base: celda repetida demasiadas veces
        path_map[row][col] += 1
        return [(row, col)], t_counter, t_pos

    # Caso recursivo: moverse en la mejor direccion disponible
    best_path = which_path_is_best(row, col, path_map)

    if best_path == "up":
        path_map[row][col] += 1
        rest, t_counter, t_pos = search_first_treasure_aux(mapa, row - 1, col, path_map, t_counter, t_pos)
        return [(row, col)] + rest, t_counter, t_pos

    elif best_path == "right":
        path_map[row][col] += 1
        rest, t_counter, t_pos = search_first_treasure_aux(mapa, row, col + 1, path_map, t_counter, t_pos)
        return [(row, col)] + rest, t_counter, t_pos

    elif best_path == "down":
        path_map[row][col] += 1
        rest, t_counter, t_pos = search_first_treasure_aux(mapa, row + 1, col, path_map, t_counter, t_pos)
        return [(row, col)] + rest, t_counter, t_pos

    elif best_path == "left":
        path_map[row][col] += 1
        rest, t_counter, t_pos = search_first_treasure_aux(mapa, row, col - 1, path_map, t_counter, t_pos)
        return [(row, col)] + rest, t_counter, t_pos


# -------------------------------------------------------
#   Buscar todos los tesoros
# -------------------------------------------------------

def search_all_treasures(mapa, row, col, num_treasures):
    """
    Punto de entrada para la busqueda de todos los tesoros.
    Inicializa el mapa de pasos y llama a la funcion recursiva.
    E: mapa (lista), row/col (int) — posicion de la entrada,
       num_treasures (int) — total de tesoros en el mapa
    S: (list_of_steps, treasures_found, treasure_pos)
    """
    path_map = map_to_path_map(mapa)
    return search_all_treasures_aux(mapa, row, col, path_map, num_treasures)


def search_all_treasures_aux(mapa, row, col, path_map, num_treasures, t_counter=0, t_pos=None):
    """
    Busqueda recursiva de todos los tesoros usando backtracking.
    Al visitar un tesoro lo marca como "Tv" para no contarlo dos veces.
    Se detiene al encontrar todos los tesoros o al repetir una celda 10 veces.
    E: mapa, path_map (listas), row/col (int),
       num_treasures (int) — total de tesoros,
       t_counter (int) — tesoros encontrados hasta ahora,
       t_pos (lista) — posiciones de tesoros encontrados
    S: (list_of_steps, t_counter, t_pos)
    """
    if t_pos is None:   # Evitar acumulacion entre llamadas
        t_pos = []

    if mapa[row][col] == "T":   # Si la celda tiene un tesoro sin visitar
        t_pos += [(row, col)]
        mapa[row][col] = "Tv"   # Marcar como visitado para no contarlo dos veces
        t_counter += 1

    if t_counter == num_treasures or path_map[row][col] == 10:  # Caso base: todos encontrados o celda repetida
        path_map[row][col] += 1
        print(t_counter)
        return [(row, col)], t_counter, t_pos

    # Caso recursivo: moverse en la mejor direccion disponible
    best_path = which_path_is_best(row, col, path_map)

    if best_path == "up":
        path_map[row][col] += 1
        steps, t_counter, t_pos = search_all_treasures_aux(mapa, row - 1, col, path_map, num_treasures, t_counter, t_pos)
        return [(row, col)] + steps, t_counter, t_pos

    elif best_path == "right":
        path_map[row][col] += 1
        steps, t_counter, t_pos = search_all_treasures_aux(mapa, row, col + 1, path_map, num_treasures, t_counter, t_pos)
        return [(row, col)] + steps, t_counter, t_pos

    elif best_path == "down":
        path_map[row][col] += 1
        steps, t_counter, t_pos = search_all_treasures_aux(mapa, row + 1, col, path_map, num_treasures, t_counter, t_pos)
        return [(row, col)] + steps, t_counter, t_pos

    elif best_path == "left":
        path_map[row][col] += 1
        steps, t_counter, t_pos = search_all_treasures_aux(mapa, row, col - 1, path_map, num_treasures, t_counter, t_pos)
        return [(row, col)] + steps, t_counter, t_pos