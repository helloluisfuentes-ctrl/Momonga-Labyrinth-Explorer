import pygame
from button import *
from images_and_constants import *

# ==============================================================================================================
# ELEMENTOS GRAFICOS
#=============================================================================================================

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGTH))
pygame.display.set_caption("Explorers of the lost laberynth")
clock = pygame.time.Clock()



# ========================= surfaces ===========================================
menu_surface = pygame.Surface((SCREEN_HEIGTH,SCREEN_HEIGTH))
menu_surface.fill((249, 219, 187))
game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGTH))
game_surface.fill("Black")
map_surface = pygame.Surface((SCREEN_HEIGTH - CELL_SIZE*2, SCREEN_HEIGTH - CELL_SIZE*2))

character_surface = momonga_explorer_img


# ======================== buttons del menu =================================================
play_btn = Button(0, 0, play_img, 1)
edit_btn = Button(SCREEN_HEIGTH/2, 0, edit_img, 1)
exit_btn = Button(SCREEN_HEIGTH - CELL_SIZE, 0, exit_img, 1)

clean_marks_btn = Button(0, CELL_SIZE, clean_marks_img, 1)
save_result_btn = Button(0, CELL_SIZE * 2, save_results_img, 1)

search_first_t_btn  = Button(CELL_SIZE*2, CELL_SIZE * 7, search_first_t_img, 1)
search_all_t_btn    = Button(CELL_SIZE * 12, CELL_SIZE * 7, search_all_t_img, 1)

create_map_btn  = Button(0, CELL_SIZE, create_map_img, 1)
import_map_btn  = Button(0, CELL_SIZE *2, import_map_img, 1)
save_map_btn    = Button(0, CELL_SIZE * 3, save_map_img, 1)

entrance_cell_btn   = Button(0, CELL_SIZE * 5, entrance_cell_img, 1)
path_cell_btn       = Button(0, CELL_SIZE * 6, path_cell_img, 1)
wall_cell_btn       = Button(0, CELL_SIZE * 7, wall_cell_img, 1)
treasure_cell_btn   = Button(0, CELL_SIZE * 8, treasure_cell_img, 1)
trap_cell_btn       = Button(0, CELL_SIZE * 9, trap_cell_img, 1)
exit_cell_btn       = Button(0, CELL_SIZE * 10, exit_cell_img, 1)

# ======================== Texto ===============================

pygame.font.init()
font = pygame.font.SysFont('font/alagard.ttf', 30)

