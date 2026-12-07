import pygame

# ======================== images =======================================================
play_img            = pygame.image.load("graphics/play_btn1.png")
edit_img            = pygame.image.load("graphics/edit_btn2.png")
exit_img            = pygame.image.load("graphics/exit_btn.png")

clean_marks_img     = pygame.image.load("graphics/clean_marks_btn.png")
save_results_img    = pygame.image.load("graphics/save_results_btn.png")

search_first_t_img  = pygame.image.load("graphics/search_first_t_btn.png")
search_all_t_img    = pygame.image.load("graphics/search_all_t_btn.png")

create_map_img      = pygame.image.load("graphics/create_map_btn.png")
import_map_img      = pygame.image.load("graphics/import_map_btn.png")
save_map_img        = pygame.image.load("graphics/save_map_btn.png")

entrance_cell_img   = pygame.image.load("graphics/entrance_cell_btn.png")
path_cell_img       = pygame.image.load("graphics/path_cell_btn.png")
wall_cell_img       = pygame.image.load("graphics/wall_cell_btn.png")
treasure_cell_img   = pygame.image.load("graphics/treasure_cell_btn.png")
trap_cell_img       = pygame.image.load("graphics/trap_cell_btn.png")
exit_cell_img       = pygame.image.load("graphics/exit_cell_btn.png")

momonga_img = pygame.image.load("graphics/momonga.png")
momonga_edit_img = pygame.image.load("graphics/momonga_edit.png")
momonga_win_img = pygame.image.load("graphics/momonga_win.png")
momonga_lose_img = pygame.image.load("graphics/momonga_lose.png")

message_box_img = pygame.image.load("graphics/message_box.png")

momonga_explorer_img = pygame.image.load("graphics/momonga_explorer.png")

treasure_img = pygame.image.load("graphics/treasure.png")
wall_img = pygame.image.load("graphics/wall.png")
entrada_img = pygame.image.load("graphics/entrada.png")
salida_img = pygame.image.load("graphics/salida.png")
trap_img = pygame.image.load("graphics/trap.png")
path_img = pygame.image.load("graphics/path.png")

path1_img = pygame.image.load("graphics/path1.png")
path2_img = pygame.image.load("graphics/path2.png")
path3_img = pygame.image.load("graphics/path3.png")
path4_img = pygame.image.load("graphics/path4.png")
path5_img = pygame.image.load("graphics/path5.png")

#=============================================================================================
# constantes
#=============================================================================================
CELL_SIZE       = 30
SCREEN_WIDTH    = CELL_SIZE*44
SCREEN_HEIGTH   = CELL_SIZE*22

ENTRANCE    = "E"
PATH        = "."
WALL        = "#"
TRAP        = "X"
EXIT        = "S"
TREASURE    = "T"

VISITED     = "V"
RETREATED   = "R"
FINAL_ROUTE = "*"

TREASURE_VISITED = "Tv"