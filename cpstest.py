import pygame

pygame.init()
clock = pygame.time.Clock()

state = "waiting"
start_time = 0
score = 0
time_left = 10000
seconds_left = 10


screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("CPS Test by Niall")
font = pygame.font.SysFont("Comic Sans", 24)
mfont  = pygame.font.SysFont("Comic Sans", 18)
sfont = pygame.font.SysFont("Comic Sans", 15)
gametitle = font.render("Niall's CPS Test", True, (20, 20, 20))
subgametitle = sfont.render("Click to start", True, (20, 20, 20))


running = True
while running:
    cps = score / 10
    screen.fill((255, 255, 255))



    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == "waiting":
                state = "running"
                start_time = pygame.time.get_ticks()
            elif state == "running":
                score += 1
        if event.type == pygame.KEYDOWN:
            if state == "done":
                if event.key == pygame.K_q:
                    running = False
                if event.key == pygame.K_r:
                    running = True
                    state = "waiting"
                    start_time = 0
                    score = 0
                    time_left = 11000
                    seconds_left = 10
        

    if state == "running":
        elapsed = pygame.time.get_ticks() - start_time
        time_left = 10000 - elapsed
        seconds_left = time_left // 1000
        if time_left <= 0:
            seconds_left = 0
            state = "done"


    if state == "done":
        game_end_text = font.render("Play again? R to restart, Q to quit", True, (20, 20, 20))
        screen.blit(game_end_text, (61, 400))
        if score < 10:
            scoredisplay = mfont.render(f"You got a score of {score}, far too low...", True, (20, 20, 20))
            screen.blit(scoredisplay, (140, 265))
        if score > 50 and score < 75:
            scoredisplay = mfont.render(f"You got a score of {score}, very well..", True, (20, 20, 20))
            screen.blit(scoredisplay, (111, 265))
        if score > 100: 
            scoredisplay = mfont.render(f"You got a score of {score}, you're insanely fast", True, (20, 20, 20))
            screen.blit(scoredisplay, (61, 265))
        cpsscore = sfont.render(f"Your CPS was {cps}", True, (20, 20, 20))
        screen.blit(cpsscore, (179, 320))

    user_clicks = font.render(f"Clicks: {score}", True, (0, 0, 0))
    user_timer = font.render(f"Time: {seconds_left}", True, (0, 0, 0))
    screen.blit(user_clicks, (185, 180))
    screen.blit(user_timer, (185, 220))
    screen.blit(gametitle, (150, 20))
    screen.blit(subgametitle, (197, 71))
    pygame.display.flip()
    clock.tick(120)

pygame.quit()  