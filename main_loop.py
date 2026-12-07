import pygame
from sys import exit
import tkinter as tk

from logic_functions import *
from images_and_constants import *
from pygame_variables import *
from bactracking import *
from button import *


# =========================================================================================================================
# Variables globales
# =========================================================================================================================

# --- Mapa ---
original_map  = txt_a_matriz("maps\\mapa_dificil.txt")
current_map   = original_map.copy()
map_width     = len(current_map[0])
map_height    = len(current_map)
current_route = [[0] * map_width] * map_height

# --- Modo de la aplicacion ---
mode        = "play"  # "play" | "edit"
search_mode = None    # "search one" | "search all"

# --- Estado del personaje ---
character_in_movement = False
character_x           = 0
character_y           = 0
character_step        = 0
list_of_steps         = []

# --- Celda seleccionada en el editor ---
selected_cell = PATH

# --- Mapa de pasos (rastro visual del recorrido) ---
map_of_steps = map_to_path_map(original_map)

# --- Tesoros ---
treasures_found     = 0
treasures_found_pos = []
total_treasures     = 0

# --- Zona de mensajes ---
message_mode = 1    # 1 = "play_start"            | 2 = "edit_start"
                    # 3 = "searching"              | 4 = "one_treasure_found"
                    # 5 = "one_treasure_not_found" | 6 = "all_treasures_found"
                    # 7 = "some_treasures_found"   | 8 = "all_treasures_not_found"
message = ""

# --- Imagenes ---
momonga_img_var = momonga_img

# =========================================================================================================================
# Inicializacion
# =========================================================================================================================

root = tk.Tk()   # Abrir ventana de tkinter para poder usar filedialog
root.withdraw()  # Esconder la ventana de tkinter

pygame.init()    # Iniciar pygame


# =========================================================================================================================
# Loop principal del juego
# =========================================================================================================================

while True:

    menu_surface.fill((17,44,54))  # Limpiar menu cada frame

    # ---------------------------------------------------------
    # Intercepcion de eventos del sistema
    # ---------------------------------------------------------

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # ---------------------------------------------------------
    # Logica del modo edicion (click izquierdo sobre el mapa)
    # ---------------------------------------------------------

    if mode == "edit":
        if pygame.mouse.get_pressed()[0]:  # [0] = click izquierdo
            current_map = change_block(map_surface, original_map, selected_cell)

    # ---------------------------------------------------------
    # Botones globales (visibles en todos los modos)
    # ---------------------------------------------------------

    if exit_btn.draw(game_surface):
        pygame.quit()
        exit()

    if play_btn.draw(menu_surface):
        mode         = "play"
        message_mode = 1
        momonga_img_var = momonga_img

    if edit_btn.draw(menu_surface):
        mode         = "edit"
        message_mode = 2
        momonga_img_var = momonga_edit_img

        character_in_movement = False
        map_of_steps          = map_to_path_map(original_map)
        treasures_found       = 0
        treasures_found_pos   = []

    # ---------------------------------------------------------
    # Botones del modo juego
    # ---------------------------------------------------------

    if mode == "play":

        if clean_marks_btn.draw(menu_surface):
            character_in_movement = False
            map_of_steps          = map_to_path_map(original_map)
            treasures_found       = 0
            treasures_found_pos   = []

        if save_result_btn.draw(menu_surface):
            if character_in_movement:
                messagebox.showerror("Wait till the search stops")
            else:
                save_result(search_mode, original_map, map_of_steps, total_treasures, treasures_found, treasures_found_pos)

        if search_first_t_btn.draw(menu_surface):
            

            current_map = [row[:] for row in original_map]  # Reiniciar mapa
            if validate_map(current_map):
                search_mode  = "search one"
                message_mode = 3
                momonga_img_var = momonga_img
                
                e_row, e_col        = find_entrance(current_map)
                map_of_steps        = map_to_path_map(current_map)
                treasures_found_pos = []
                total_treasures     = how_many_treasures(current_map)

                list_of_steps, treasures_found, treasures_found_pos = search_first_treasure(current_map, e_row, e_col)

                character_in_movement = True
                character_step        = -1

        if search_all_t_btn.draw(menu_surface):
            

            current_map = [row[:] for row in original_map]  # Reiniciar mapa
            if validate_map(current_map):
                search_mode  = "search all"
                message_mode = 3
                momonga_img_var = momonga_img
                
                e_row, e_col        = find_entrance(current_map)
                map_of_steps        = map_to_path_map(current_map)
                treasures_found_pos = []
                total_treasures     = how_many_treasures(current_map)

                list_of_steps, treasures_found, treasures_found_pos = search_all_treasures(current_map, e_row, e_col, total_treasures)

                character_in_movement = True
                character_step        = -1

    # ---------------------------------------------------------
    # Botones del modo editor
    # ---------------------------------------------------------

    elif mode == "edit":

        # --- Gestion del mapa ---
        if create_map_btn.draw(menu_surface):
            empty_map = create_empty_map()
            if empty_map:
                original_map = empty_map

        if import_map_btn.draw(menu_surface):
            new_map = change_map()
            if new_map:
                original_map = new_map

        if save_map_btn.draw(menu_surface):
            save_map(original_map)

        # --- Seleccion de tipo de celda ---
        if entrance_cell_btn.draw(menu_surface): selected_cell = ENTRANCE
        if path_cell_btn.draw(menu_surface):     selected_cell = PATH
        if wall_cell_btn.draw(menu_surface):     selected_cell = WALL
        if treasure_cell_btn.draw(menu_surface): selected_cell = TREASURE
        if trap_cell_btn.draw(menu_surface):     selected_cell = TRAP
        if exit_cell_btn.draw(menu_surface):     selected_cell = EXIT

    # ---------------------------------------------------------
    # Dibujar texto
    # ---------------------------------------------------------
    menu_surface.blit(message_box_img,(0, 17 * CELL_SIZE))
    message = select_message(message_mode, treasures_found_pos, total_treasures, treasures_found)
    draw_multiline(menu_surface, font, message, "White", 8* CELL_SIZE, 18 * CELL_SIZE, max_width=SCREEN_HEIGTH - 8*CELL_SIZE)

    # ---------------------------------------------------------
    # Dibujar imagenes
    # ---------------------------------------------------------
    menu_surface.blit(momonga_img_var, (0, 12 * CELL_SIZE))
    
    # ---------------------------------------------------------
    # Dibujar el mapa y el rastro de pasos
    # ---------------------------------------------------------

    update_map(map_surface, original_map)
    update_map_of_steps(map_surface, map_of_steps)

    # ---------------------------------------------------------
    # Animar el personaje moviendose por el recorrido
    # ---------------------------------------------------------

    if character_in_movement:
        character_step += 1

        if character_step < len(list_of_steps):
            posx = list_of_steps[character_step][1]
            posy = list_of_steps[character_step][0]

            character_x = posx * CELL_SIZE
            character_y = posy * CELL_SIZE

            map_of_steps[posy][posx] += 1  # Registrar paso en el mapa de pasos

        else:
            character_in_movement = False  # El recorrido termino

            # Actualizar mensaje y imagen segun resultado de la busqueda
            if search_mode == "search one":
                if treasures_found >= 1:
                    message_mode = 4
                    momonga_img_var = momonga_win_img
                else:
                    message_mode = 5
                    momonga_img_var = momonga_lose_img
                    
            elif search_mode == "search all":
                if treasures_found == total_treasures:
                    message_mode = 6
                    momonga_img_var = momonga_win_img
                elif treasures_found >= 1:
                    message_mode = 7
                    momonga_img_var = momonga_lose_img
                else:
                    message_mode = 8
                    momonga_img_var = momonga_lose_img

        map_surface.blit(character_surface, (character_x, character_y))  # Dibujar personaje

    # ---------------------------------------------------------
    # Componer y mostrar la pantalla
    # ---------------------------------------------------------

    screen.blit(menu_surface, (0, 0))
    screen.blit(game_surface, (SCREEN_HEIGTH, 0))
    game_surface.blit(map_surface, (CELL_SIZE, CELL_SIZE))

    pygame.display.update()
    clock.tick(10)