import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mieszkoware")

clock = pygame.time.Clock()

FONT_BIG = pygame.font.SysFont(None, 72)
FONT_MED = pygame.font.SysFont(None, 48)
FONT_SMALL = pygame.font.SysFont(None, 32)

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
RED = (220, 50, 50)
GREEN = (50, 220, 50)
BLUE = (50, 120, 255)
YELLOW = (255, 220, 0)

score = 0
lives = 3
difficulty = 1


class ClickSquareGame:
    def __init__(self):
        self.rect = pygame.Rect(
            random.randint(100, WIDTH - 180),
            random.randint(100, HEIGHT - 180),
            80,
            80,
        )
        self.complete = False

    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.rect.collidepoint(event.pos):
                    self.complete = True

    def draw(self):
        screen.fill((40, 40, 70))

        txt = FONT_MED.render("CLICK!", True, WHITE)
        screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, 30))

        pygame.draw.rect(screen, RED, self.rect)


class KeyPressGame:
    def __init__(self):
        self.key = random.choice(
            [pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f]
        )
        self.complete = False

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == self.key:
                    self.complete = True

    def draw(self):
        screen.fill((30, 70, 40))

        name = pygame.key.name(self.key).upper()

        txt = FONT_MED.render("PRESS", True, WHITE)
        screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, 80))

        keytxt = FONT_BIG.render(name, True, YELLOW)
        screen.blit(
            keytxt,
            (WIDTH // 2 - keytxt.get_width() // 2, 220)
        )


class CatchGame:
    def __init__(self):
        self.player = pygame.Rect(WIDTH // 2 - 50, HEIGHT - 80, 100, 20)

        self.item = pygame.Rect(
            random.randint(50, WIDTH - 50),
            -30,
            30,
            30,
        )

        self.speed = 5
        self.complete = False

    def update(self, events):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.player.x -= 8

        if keys[pygame.K_RIGHT]:
            self.player.x += 8

        self.player.clamp_ip(screen.get_rect())

        self.item.y += self.speed

        if self.player.colliderect(self.item):
            self.complete = True

    def draw(self):
        screen.fill((70, 40, 20))

        txt = FONT_MED.render("CATCH!", True, WHITE)
        screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, 40))

        pygame.draw.rect(screen, BLUE, self.player)
        pygame.draw.rect(screen, YELLOW, self.item)


class SpamSpaceGame:
    def __init__(self):
        self.count = 0
        self.complete = False

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.count += 1

        if self.count >= 15:
            self.complete = True

    def draw(self):
        screen.fill((20, 60, 100))

        txt = FONT_MED.render("SPAM SPACE!", True, WHITE)
        screen.blit(txt, (250, 100))

        counter = FONT_BIG.render(str(self.count), True, YELLOW)
        screen.blit(counter, (380, 250))

class DodgeGame:
    def __init__(self):
        self.player = pygame.Rect(380, 500, 40, 40)

        self.enemy = pygame.Rect(0, 250, 80, 80)

        self.timer = 120
        self.complete = False

    def update(self, events):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.player.x -= 6
        if keys[pygame.K_RIGHT]:
            self.player.x += 6

        self.enemy.x += 8

        if self.enemy.right > WIDTH:
            self.enemy.left = 0

        if self.player.colliderect(self.enemy):
            self.timer = -999

        self.timer -= 1

        if self.timer <= 0:
            self.complete = True

    def draw(self):
        screen.fill((40, 0, 0))
        pygame.draw.rect(screen, GREEN, self.player)
        pygame.draw.rect(screen, RED, self.enemy)

class FindZabkaGame:
    def __init__(self):
        self.complete = False

        self.zabka = pygame.Rect(
            random.randint(100, 650),
            random.randint(100, 450),
            60,
            60,
        )

        self.fakes = []

        for _ in range(15):
            self.fakes.append(
                pygame.Rect(
                    random.randint(0, 750),
                    random.randint(0, 550),
                    40,
                    40,
                )
            )

    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.zabka.collidepoint(event.pos):
                    self.complete = True

    def draw(self):
        screen.fill(WHITE)

        for rect in self.fakes:
            pygame.draw.rect(screen, (180, 180, 180), rect)

        pygame.draw.rect(screen, GREEN, self.zabka)

class RentGame:
    def __init__(self):
        self.money = 0
        self.complete = False

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.money += 100

        if self.money >= 1000:
            self.complete = True

    def draw(self):
        screen.fill((80, 60, 20))

        txt = FONT_MED.render("PAY CZYNSZ!", True, WHITE)
        screen.blit(txt, (220, 100))

        money = FONT_BIG.render(f"{self.money} zl", True, YELLOW)
        screen.blit(money, (260, 250))

class PierogiGame:
    def __init__(self):
        self.player = pygame.Rect(350, 520, 100, 20)

        self.pierogi = []

        for _ in range(5):
            self.pierogi.append(
                pygame.Rect(
                    random.randint(0, WIDTH - 25),
                    random.randint(-400, 0),
                    25,
                    25,
                )
            )

        self.complete = False

    def update(self, events):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.player.x -= 8

        if keys[pygame.K_RIGHT]:
            self.player.x += 8

        self.player.clamp_ip(screen.get_rect())

        for p in self.pierogi:
            p.y += 6

            if self.player.colliderect(p):
                self.complete = True

    def draw(self):
        screen.fill((255, 240, 200))

        pygame.draw.rect(screen, BLUE, self.player)

        for p in self.pierogi:
            pygame.draw.ellipse(screen, YELLOW, p)
            
class PopupGame:
    def __init__(self):
        self.window = pygame.Rect(200, 150, 400, 250)
        self.xbutton = pygame.Rect(550, 160, 40, 40)
        self.complete = False

    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.xbutton.collidepoint(event.pos):
                    self.complete = True

    def draw(self):
        screen.fill((100, 100, 100))

        pygame.draw.rect(screen, WHITE, self.window)
        pygame.draw.rect(screen, RED, self.xbutton)

        txt = FONT_SMALL.render("FREE BITCOIN", True, BLACK)
        screen.blit(txt, (260, 250))

class ReverseGame:
    def __init__(self):
        self.target = random.choice(
            [pygame.K_LEFT, pygame.K_RIGHT]
        )

        self.complete = False

    def update(self, events):
        wanted = (
            pygame.K_RIGHT
            if self.target == pygame.K_LEFT
            else pygame.K_LEFT
        )

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == wanted:
                    self.complete = True

    def draw(self):
        screen.fill((60, 20, 80))

        arrow = (
            "LEFT"
            if self.target == pygame.K_LEFT
            else "RIGHT"
        )

        txt = FONT_MED.render(
            f"PRESS OPPOSITE OF {arrow}",
            True,
            WHITE,
        )

        screen.blit(txt, (100, 250))

def random_game():
    return random.choice([
        ClickSquareGame(),
        KeyPressGame(),
        CatchGame(),
        SpamSpaceGame(),
        DodgeGame(),
        FindZabkaGame(),
        RentGame(),
        PierogiGame(),
        PopupGame(),
        ReverseGame()
    ])


current_game = random_game()

round_time = 3.0
start_ticks = pygame.time.get_ticks()

running = True

while running:
    dt = clock.tick(60) / 1000

    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            running = False

    elapsed = (pygame.time.get_ticks() - start_ticks) / 1000
    remaining = round_time - elapsed

    current_game.update(events)

    if current_game.complete:
        score += 1

        difficulty += 0.1
        round_time = max(1.0, 3.0 - difficulty * 0.1)

        current_game = random_game()
        start_ticks = pygame.time.get_ticks()

    if remaining <= 0:
        lives -= 1

        current_game = random_game()
        start_ticks = pygame.time.get_ticks()

        if lives <= 0:
            break

    current_game.draw()

    score_text = FONT_SMALL.render(
        f"Score: {score}",
        True,
        WHITE
    )

    lives_text = FONT_SMALL.render(
        f"Lives: {lives}",
        True,
        WHITE
    )

    timer_text = FONT_SMALL.render(
        f"Time: {remaining:.1f}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 40))
    screen.blit(timer_text, (10, 70))

    pygame.display.flip()

# Game Over Screen
while True:
    screen.fill(BLACK)

    title = FONT_BIG.render("MIESZKOWARE", True, RED)
    gameover = FONT_MED.render("GAME OVER", True, WHITE)
    finalscore = FONT_MED.render(
        f"Score: {score}",
        True,
        YELLOW
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 120)
    )

    screen.blit(
        gameover,
        (WIDTH // 2 - gameover.get_width() // 2, 250)
    )

    screen.blit(
        finalscore,
        (WIDTH // 2 - finalscore.get_width() // 2, 320)
    )

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    clock.tick(60)