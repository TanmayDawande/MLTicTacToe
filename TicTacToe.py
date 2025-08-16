import pygame
import math
import requests

pygame.init()

# Screen
WIDTH = 500
ROWS = 3
win = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("TicTacToe")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Images
X_IMAGE = pygame.transform.scale(pygame.image.load("download1.jpg"), (150, 150))
O_IMAGE = pygame.transform.scale(pygame.image.load("download2.png"), (150, 150))

# Fonts
END_FONT = pygame.font.SysFont('courier', 40)


def draw_grid():
    gap = WIDTH // ROWS

    # Starting points
    x = 0
    y = 0

    for i in range(ROWS):
        x = i * gap

        pygame.draw.line(win, GRAY, (x, 0), (x, WIDTH), 3)
        pygame.draw.line(win, GRAY, (0, x), (WIDTH, x), 3)


def initialize_grid():
    dis_to_cen = WIDTH // ROWS // 2

    # Initializing the array
    game_array = [[None, None, None], [None, None, None], [None, None, None]]

    for i in range(len(game_array)):
        for j in range(len(game_array[i])):
            x = dis_to_cen * (2 * j + 1)
            y = dis_to_cen * (2 * i + 1)

            # Adding centre coordinates
            game_array[i][j] = (x, y, "", True)

    return game_array


def click(game_array):
    global x_turn, o_turn, images

    # Mouse position
    m_x, m_y = pygame.mouse.get_pos()

    for i in range(len(game_array)):
        data1 = "EMPTY"
        data2 = "EMPTY"
        data3 = "EMPTY"
        data4 = "EMPTY"
        data5 = "EMPTY"
        data6 = "EMPTY"
        data7 = "EMPTY"
        data8 = "EMPTY"
        data9 = "EMPTY"
        for j in range(len(game_array[i])):
            x, y, char, can_play = game_array[i][j]

            # Distance between mouse and the centre of the square
            dis = math.sqrt((x - m_x) ** 2 + (y - m_y) ** 2)

            # If it's inside the square
            if dis < WIDTH // ROWS // 2 and can_play:
                a = 0
                b = 0

                if x_turn:  # If it's X's turn
                    images.append((x, y, X_IMAGE))
                    x_turn = False
                    o_turn = True
                    game_array[i][j] = (x, y, 'x', False)
                    print(x,y)
                    if x == 83 and y==83:
                        box = 'top left'
                    if x == 249 and y==83:
                        box = 'top middle'
                    if x == 415 and y==83:
                        box = 'top right'
                    if x == 83 and y==249:
                        box = 'middle left'
                    if x == 249 and y==249:
                        box = 'middle middle'
                    if x == 415 and y==249:
                        box = 'right middle'
                    if x == 83 and y==415:
                        box = 'bottom left'
                    if x == 249 and y==415:
                        box = 'bottom middle'
                    if x == 415 and y==415:
                        box = 'bottom right'
                    print(box)

                def classify(numbers):
                    key = "1d5a4720-6243-11ed-8957-090d40f13ce82687ffef-ce3e-4d1f-b898-72905d5af786"
                    url = "https://machinelearningforkids.co.uk/api/scratch/" + key + "/classify"

                    response = requests.post(url, json={"data": numbers})

                    if response.ok:
                        responseData = response.json()
                        topMatch = responseData[0]
                        return topMatch
                    else:
                        response.raise_for_status()


                if box == 'top left':
                    data1 = "PLAYER"
                if box == 'top middle':
                    data2 = "PLAYER"
                if box == 'top right':
                    data3 = "PLAYER"
                if box == 'middle left':
                    data4 = "PLAYER"
                if box == 'middle middle':
                    data5 = "PLAYER"
                if box == 'bottom left':
                    data6 = "PLAYER"
                if box == 'bottom middle':
                    data7 = "PLAYER"
                if box == 'bottom right':
                    data8 = "PLAYER"
                if box == 'top left':
                    data9 = "PLAYER"



                demo = classify([data1, data2, data3, data4, data5, data6, data7, data8, data9])

                label = demo["class_name"]
                confidence = demo["confidence"]

                # CHANGE THIS to do something different with the result
                print("result: '%s' with %d%% confidence" % (label, confidence))

                if label == 'top_left':
                    a = 83
                    b= 83
                if label == 'top_middle':
                    a = 249
                    b= 83
                if label == 'top_right':
                    a = 415
                    b= 83
                if label == 'middle_left':
                    a = 83
                    b= 249
                if label == 'middle_middle':
                    a = 249
                    b=249
                if label == 'middle_right':
                    a = 415
                    b= 249
                if label == 'bottom_right':
                    a = 83
                    b= 415
                if label == 'bottom_middle':
                    a = 249
                    b= 415
                if label == 'bottom_right':
                    a = 415
                    b= 415
            elif o_turn:  # If it's O's turn
                images.append((a, b, O_IMAGE))
                x_turn = True
                o_turn = False
                game_array[i][j] = (a,b, 'o', False)


# Checking if someone has won
def has_won(game_array):
    # Checking rows
    for row in range(len(game_array)):
        if (game_array[0][2] == game_array[1][2] == game_array[2][2]) and game_array[0][2] != "":
            display_message(game_array[0][2].upper() + " has won!")
            return True

    # Checking columns
    for col in range(len(game_array)):
        if (game_array[0][2] == game_array[1][2] == game_array[2][2]) and game_array[0][2] != "":
            display_message(game_array[0][2].upper() + " has won!")
            return True

    # Checking main diagonal
    if (game_array[0][0][2] == game_array[1][1][2] == game_array[2][2][2]) and game_array[0][0][2] != "":
        display_message(game_array[0][0][2].upper() + " has won!")
        return True

    # Checking reverse diagonal
    if (game_array[0][2][2] == game_array[1][1][2] == game_array[2][0][2]) and game_array[0][2][2] != "":
        display_message(game_array[0][2][2].upper() + " has won!")
        return True

    return False


def has_drawn(game_array):
    for i in range(len(game_array)):
        for j in range(len(game_array[i])):
            if game_array[i][j][2] == "":
                return False

    display_message("It's a draw!")
    return True


def display_message(content):
    pygame.time.delay(500)
    win.fill(WHITE)
    end_text = END_FONT.render(content, 1, BLACK)
    win.blit(end_text, ((WIDTH - end_text.get_width()) // 2, (WIDTH - end_text.get_height()) // 2))
    pygame.display.update()
    pygame.time.delay(3000)


def render():
    win.fill(WHITE)
    draw_grid()

    # Drawing X's and O's
    for image in images:
        x, y, IMAGE = image
        win.blit(IMAGE, (x - IMAGE.get_width() // 2, y - IMAGE.get_height() // 2))

    pygame.display.update()


def main():
    global x_turn, o_turn, images, draw

    images = []
    draw = False

    run = True

    x_turn = True
    o_turn = False

    game_array = initialize_grid()

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                click(game_array)

        render()

        if has_won(game_array) or has_drawn(game_array):
            run = False


while True:
    if __name__ == '__main__':
        main()