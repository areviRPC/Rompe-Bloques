# usar -m pip install pygame para la dependencia


import pygame
import random

pygame.init()

timer = pygame.time.Clock()
fps = 60   
pink = (255, 192, 203)
yellow = (255, 255, 0)
black = (0,0,0)
WIDTH = 500
HEIGHT = 650
player_x = 190

# Caracteristicas de la pelota
ball_x = WIDTH//2
ball_y = HEIGHT - 30
ball_x_direction = 0
ball_y_direction = 0
ball_x_speed = 4
ball_y_speed = 4

# caracteristicas del jugador 
player_speed = 8
player_direction = 0


#Definicion de colores 
red = (255,0,0)
oranje = (255,165,0)
yellow = (255,255,0)
green = (0,255,0)
blue = (0,0,255)
purple = (128,0,128)
# Board (fijo y random)
#fijo
#board = [[5,5,5,5,5],[4,4,4,4,4],[3,3,3,3,3],[2,2,2,2,2],[1,1,1,1,1]]
#random 
board = []
create_new = True
#Diccionario de colores
colors = [red,oranje,green,blue,purple]

screen = pygame.display.set_mode((WIDTH, HEIGHT))

#activacion del juego 
active = False

#Manejo de puntuacion 
score = 0


front = pygame.font.Font('freesansbold.ttf', 30)

#funcion para crear el tablero
def create_new_board():
    board = [[1]]
    return board

# funcion para pintar cuadros
def draw_board(board):
    board_squares = []
    for i in range(len(board)):
        for j in range(len(board[i])):
            # si el valor es mayor a 0 dibuja el cuadro, sino desaparece   
            if board[i][j] > 0:
                piece = pygame.draw.rect(screen, colors[(board[i][j] - 1)] , [j * 100, i * 40, 98, 38])
                top = pygame.rect.Rect((j * 100, i * 40), (98, 1))
                bot = pygame.rect.Rect((j * 100, (i *40) +37), (98, 1))
                left = pygame.rect.Rect((j * 100, i * 40), (37 ,1))
                right = pygame.rect.Rect(((j * 100) + 97, i * 40), (37 ,1))

                board_squares.append([top, bot, left, right, (i,j)])


    return board_squares 

run = True
while run: 
    #Relleno de la pantalla 
    screen.fill(black)
    timer.tick(fps)
    if create_new == True:
        #crear el tablero
        board = create_new_board()
        create_new = False

    #Dibuar pantalla 
    squares = draw_board(board)

    player = pygame.draw.rect(screen, yellow, [player_x , HEIGHT - 20, 120, 15], 0 , 3)
    ball = pygame.draw.circle(screen, pink, (ball_x , ball_y), 10)

    # Eventos del juego 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        # Control inicio juego 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not active:
                active = True
                ball_y_direction = -1
                ball_x_direction = random.choice([-1,1])
            if event.key == pygame.K_RIGHT and active:
                player_direction = 1
            if event.key == pygame.K_LEFT and active:
                player_direction = -1   
        #Control vacio
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                player_direction = 0
            if event.key == pygame.K_LEFT:
                player_direction = 0   

    #Colisiones de la pelota
    if ball_x <= 10 or ball_x >= WIDTH - 10:
        ball_x_direction *= -1

    # Lista de cuadros 
    for i in range(len(squares)):
        # top , bot , left , right , coordenadas
        if ball.colliderect(squares[i][0]) or ball.colliderect(squares[i][1]): 
            ball_y_direction *= -1
            board[squares[i][4][0]][squares[i][4][1]] -= 1
            score += 100 #puntuacion
            print(len(squares))

        if ((ball.colliderect(squares[i][2])) and ball_x_direction == 1) or \
                ((ball.colliderect(squares[i][3])) and ball_x_direction == -1): 
            ball_x_direction *= -1
            board[squares[i][4][0]][squares[i][4][1]] -= 1
            score += 100 #puntuacion
            print(len(squares))





    # Dinamica de la pelota
    if ball.colliderect(player): 

        if player_direction == ball_x_direction:
            ball_x_speed += 1
        elif player_direction == -ball_x_direction and ball_x_speed > 1:
            ball_x_speed -= 1
        elif player_direction == -ball_x_direction and ball_x_speed == 1:
            ball_x_direction *= -1

        ball_y_direction *= -1


    #Movimiento de la pelota
    ball_y += ball_y_direction * ball_y_speed
    ball_x += ball_x_direction * ball_x_speed
    #Movimiento del jugador
    player_x += player_direction * player_speed
    #Pelota contra el techo 
    if ball_y <= 10:
        ball_y = 10
        ball_y_direction *= -1

    #Como ganar


    #Como perder

    
    if len(squares) == 0: 
        final_text = front.render(f"Ganaste! tu puntaje es: {score}", True, (255, 255, 255))
        text_rect = final_text.get_rect(center=(WIDTH//2, HEIGHT//2))
        # active_text = front.render("presiona espacio para jugar de nuevo", True, (255, 255, 255))
        screen.blit(final_text, text_rect)
        active = False
        player_x = 190
        ball_x_direction = 0
        ball_y_direction = 0
        ball_x = WIDTH//2
        ball_y = HEIGHT - 30

    if ball_y >= HEIGHT - 10:
        score = 0
        active = False
        player_x = 190
        ball_x_direction = 0
        ball_y_direction = 0
        ball_x = WIDTH//2
        ball_y = HEIGHT - 30
        ball_x_speed = 4
        ball_y_speed = 4  
        #creacion nuevo tablero
        create_new = True


    # Aumento de puntuacion
    score_text = front.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10 ,5))

    if not active:
        active_text = front.render("Presiona espacio para jugar", True, (255, 255, 255))    
        text_rect = active_text.get_rect(center=(WIDTH//2, HEIGHT//2))
        
        screen.blit(active_text,text_rect)

    pygame.display.flip()
pygame.quit()