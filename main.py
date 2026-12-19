import pygame
import random
import math
import sys

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
W, H = screen.get_size()
pygame.display.set_caption("NIVAS PUZZLE MASTER 100")
clock = pygame.time.Clock()

BG = (10, 14, 36)
WHITE = (255, 255, 255)
CYAN = (0, 225, 255)
GOLD = (255, 195, 30)
GREEN = (30, 225, 145)
PURPLE = (125, 65, 255)
PINK = (255, 65, 160)
DARK = (28, 35, 68)
COLORS = [
    (255, 65, 105), (255, 135, 40), (245, 190, 35),
    (20, 185, 125), (20, 155, 225), (95, 80, 255),
    (175, 65, 235), (235, 55, 165), (30, 190, 190)
]

level, moves, won, rating = 1, 0, False, 0
board, particles = [], []

def font(size, bold=True):
    return pygame.font.SysFont("arial", max(12, int(size)), bold=bold)

def text(msg, size, color, x, y):
    img = font(size).render(str(msg), True, color)
    screen.blit(img, img.get_rect(center=(int(x), int(y))))

def grid_size():
    # Levels 1-4 increase from 3x3 to 6x6; later levels stay 6x6.
    return min(3 + level - 1, 6)

def new_game():
    global board, moves, won, rating
    n = grid_size()
    board = list(range(1, n*n)) + [0]
    moves, won, rating = 0, False, 0
    previous = -1
    # Shuffle by legal moves, so the puzzle is always solvable.
    for _ in range(150 + level * 20):
        empty = board.index(0)
        choices = [
            i for i in range(n*n)
            if abs(i//n-empty//n) + abs(i%n-empty%n) == 1
            and i != previous
        ]
        if choices:
            p = random.choice(choices)
            board[empty], board[p] = board[p], board[empty]
            previous = empty

def button(msg, rect, color):
    pygame.draw.rect(screen, color, rect, border_radius=16)
    pygame.draw.rect(screen, CYAN, rect, 2, border_radius=16)
    text(msg, rect.height*.38, WHITE, rect.centerx, rect.centery)

def get_board_rect():
    n = grid_size()
    size = min(int(W*.91), int(H*.53))
    cell = size/n
    x = (W-size)/2
    y = H*.29 + (H*.53-size)/2
    return pygame.Rect(int(x), int(y), int(size), int(size)), cell

def draw_board():
    area, cell = get_board_rect()
    n = grid_size()
    for i, value in enumerate(board):
        x = area.x + (i % n) * cell
        y = area.y + (i // n) * cell
        rect = pygame.Rect(int(x+3), int(y+3), int(cell-6), int(cell-6))
        if value == 0:
            pygame.draw.rect(screen, DARK, rect, border_radius=12)
        else:
            color = COLORS[(value-1) % len(COLORS)]
            pygame.draw.rect(screen, color, rect, border_radius=12)
            pygame.draw.rect(screen, WHITE, rect, 2, border_radius=12)
            text(value, cell*.40, WHITE, rect.centerx, rect.centery)
    return area, cell

def shuffle_particles():
    global particles
    particles = [
        [random.randint(0, W), random.randint(-H, H),
         random.choice(COLORS), random.randint(3, 8), random.randint(2, 7)]
        for _ in range(100)
    ]

def draw_header():
    text("NIVAS", H*.055, CYAN, W/2, H*.065)
    text("PUZZLE MASTER 100", H*.026, PINK, W/2, H*.12)
    pygame.draw.rect(screen, DARK, (W*.06, H*.16, W*.88, H*.085), border_radius=16)
    text("LEVEL " + str(level) + "/100", H*.025, GOLD, W*.27, H*.202)
    text("MOVES " + str(moves), H*.025, CYAN, W*.72, H*.202)

def draw_game():
    screen.fill(BG)
    draw_header()
    draw_board()
    text("Arrange numbers in order", H*.023, WHITE, W/2, H*.265)
    button("RESTART", pygame.Rect(W*.08, H*.86, W*.38, H*.065), PURPLE)
    button("NEXT LEVEL", pygame.Rect(W*.54, H*.86, W*.38, H*.065), (25, 135, 110))

def draw_trophy():
    cx, y = W/2, H*.34
    pygame.draw.rect(screen, GOLD, (cx-W*.09, y, W*.18, H*.09), border_radius=12)
    pygame.draw.arc(screen, GOLD, (cx-W*.17, y, W*.13, H*.12), 4.7, 1.7, 9)
    pygame.draw.arc(screen, GOLD, (cx+W*.04, y, W*.13, H*.12), 1.5, 4.6, 9)
    pygame.draw.rect(screen, GOLD, (cx-W*.025, y+H*.09, W*.05, H*.045))
    pygame.draw.rect(screen, GOLD, (cx-W*.11, y+H*.13, W*.22, H*.018), border_radius=5)
    text("★", H*.05, WHITE, cx, y+H*.045)

def draw_win():
    screen.fill((15, 18, 48))
    for p in particles:
        pygame.draw.rect(screen, p[2], (int(p[0]), int(p[1]), p[3], p[4]))
        p[1] += p[4]
        p[0] += math.sin(p[1]/20)*1.5
        if p[1] > H:
            p[1], p[0] = random.randint(-100, -10), random.randint(0, W)
    text("CONGRATULATIONS!", H*.047, GOLD, W/2, H*.13)
    text("LEVEL COMPLETED!", H*.03, GREEN, W/2, H*.20)
    draw_trophy()
    text("AMAZING PERFORMANCE!", H*.027, CYAN, W/2, H*.57)
    text("TOTAL MOVES: " + str(moves), H*.025, WHITE, W/2, H*.63)
    text("RATE YOUR GAME", H*.026, WHITE, W/2, H*.70)
    for i in range(5):
        color = GOLD if rating >= i+1 else (85, 90, 120)
        text("★", H*.06, color, W*.22+i*W*.14, H*.76)
    if rating:
        text("THANK YOU FOR FEEDBACK!", H*.021, GREEN, W/2, H*.81)
    button("NEXT LEVEL", pygame.Rect(W*.15, H*.86, W*.70, H*.06), PURPLE)
    button("PLAY AGAIN", pygame.Rect(W*.15, H*.93, W*.70, H*.055), (20, 135, 120))

def move_tile(pos, area, cell):
    global moves, won
    if won:
        return
    n = grid_size()
    x, y = pos
    col, row = int((x-area.x)//cell), int((y-area.y)//cell)
    if 0 <= row < n and 0 <= col < n:
        index, empty = row*n+col, board.index(0)
        if abs(index//n-empty//n) + abs(index%n-empty%n) == 1:
            board[index], board[empty] = board[empty], board[index]
            moves += 1
            if board == list(range(1, n*n)) + [0]:
                won = True
                shuffle_particles()

def main():
    global running, level, rating
    new_game()
    running = True
    while running:
        clock.tick(40)
        draw_win() if won else draw_game()
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                x, y = pos
                if won:
                    if H*.86 <= y <= H*.925 and W*.15 <= x <= W*.85:
                        if level < 100:
                            level += 1
                        else:
                            level = 1
                        new_game()
                    elif H*.93 <= y <= H and W*.15 <= x <= W*.85:
                        new_game()
                    elif H*.725 <= y <= H*.795:
                        rating = max(1, min(5, round((x/W-.22)/.14)+1))
                elif H*.86 <= y <= H*.925:
                    if x < W/2:
                        new_game()
                else:
                    area, cell = get_board_rect()
                    move_tile(pos, area, cell)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
