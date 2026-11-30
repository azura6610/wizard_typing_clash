#final project
import asyncio
import pygame 
import final_helpers
from potter import Potter
from ghost import Ghost
from snake import Snake
from dementor import Dementor
from voldemort import Voldemort
import random

filename = "typing_scores.txt" #for the leaderboard

#set up screen size
TS = 50

WIDTH = 22*TS #x goes from 0 to 1100
HEIGHT = 12*TS #y goes from 0 to 600
SIZE = (WIDTH, HEIGHT)

#initialize pygame and display canvas first for web compatibility
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wizard Typing Clash")

#protect background music loading so browser audio locks don't crash startup
try:
    pygame.mixer.init()
    pygame.mixer.music.load("Harry_Potter_-_Theme_Song_(mp3.pm).mp3")
    pygame.mixer.music.set_volume(1)
    pygame.mixer.music.play(-1)
except Exception as audio_err:
    print("Audio warning:", audio_err)

async def main():
    print("Starting Wizard Typing Clash main loop...")
    inloop = True #overall game loop so can replay when die or finish

    while inloop:
        
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                inloop = False
                
        if not inloop:
            break

        level = 1 #level starts at one (1-4)

        print("Loading welcome and level 1 assets...")
        #initial background images for welcome screen/ multiple bc moves
        welcome_fps = [
            "project screens/welcome(1).jpg",
            "project screens/welcome(2).jpg",
            "project screens/welcome(3).jpg"
        ]
        welcome_images = [
            final_helpers.background(welcome_fps[0], 0.4),
            final_helpers.background(welcome_fps[1], 0.4),
            final_helpers.background(welcome_fps[2], 0.4)
        ]
        
        info_image, levelup_images, level_screen = final_helpers.load_level_assets(level)

        #initial score
        score = 0

        #initialize harry potter/ everyone/ enemies
        harry = Potter()
        snake = Snake()
        voldemort = Voldemort()
        ghosts = []
        dements = []
        hearts = []
        snake_hearts = []
        vold_hearts = []
        
        for i in range(1,6): #makes 5 hearts for harry 
            heart = final_helpers.make_heart()
            hearts.append(heart)
           
        for i in range(1,6): #makes 5 hearts for the snake 
            heart = final_helpers.make_heart()
            snake_hearts.append(heart)
            
        for i in range(1,8): #makes 7 hearts for the voldemort 
            heart = final_helpers.make_heart()
            vold_hearts.append(heart)
        
        #tick-based timers (replaces pygame.time.set_timer for browser compatibility)
        ghost_interval = random.randint(4, 7) * 1000
        snake_interval = 10000
        dement_interval = random.randint(1000, 2000)
        vold_interval = 7000

        now = pygame.time.get_ticks()
        last_ghost_spawn = now
        last_snake_attack = now
        last_dement_spawn = now
        last_vold_attack = now
        
        #text input
        text = ""
        name = ""
        
        #booleans to control game logic/loops
        playing = True
        starting_screen = True
        info_screen = False
        game_over = False
        intro = True

        #controls animation for welcome screen
        clock = pygame.time.Clock()
        current_frame = 0
        frame_timer = pygame.time.get_ticks()
        frame_interval = 200
        
        #for level 1
        num_ghosts = 10
        ghosts_spawned = 0
        death_count = 0
        
        #for level 3 to initialize dementors
        num_dementors = 30
        dements_spawned = 0
        dement_death_count = 0
        expecto_cooldown = 10000
        expecto_start_time = -expecto_cooldown
        
        #for level 4 shield
        sheild_cooldown = 10000
        sheild_start_time = -sheild_cooldown

        #screen for level change
        level_transitioning = False
        transition_start_time = 0
        transition_delay = 1000
        next_level = 1
        
        #for health spells
        spells_remain = 2
        spells_remain2 = 3
        spells_remain3 = 3
        
        health_spell = "reparo"

        print("Entering welcome screen...")
        #game loop 
        while playing:
                    
            #initial game screen 
            while starting_screen and playing:
                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        playing = False
                        inloop = False
                        
                    if e.type == pygame.KEYDOWN:
                        if e.key == pygame.K_RETURN:
                            starting_screen = False
                            print("Enter pressed!")
                            info_screen = True
                            
                current_tick = pygame.time.get_ticks()
                if current_tick - frame_timer >= frame_interval:
                    current_frame = (current_frame + 1) % len(welcome_images)
                    frame_timer = current_tick
                
                screen.blit(welcome_images[current_frame], (0,0))
                pygame.display.flip()
                clock.tick(60)
                await asyncio.sleep(0)
                
            while info_screen and playing:
                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        playing = False
                        inloop = False
                        
                    if e.type == pygame.KEYDOWN:
                        if e.key == pygame.K_SPACE:
                            info_screen = False
                            #reset enemy timers right when gameplay starts
                            reset_now = pygame.time.get_ticks()
                            last_ghost_spawn = reset_now
                            last_snake_attack = reset_now
                            last_dement_spawn = reset_now
                            last_vold_attack = reset_now
                
                screen.blit(info_image, (0,0))
                pygame.display.flip()
                clock.tick(60)
                await asyncio.sleep(0)
                
            if not playing:
                break
            
            #main game now
            final_helpers.get_level_background(level, screen, score)
            final_helpers.write_message(screen, text if text else "-", WIDTH/2, 6*TS, 40, (218, 165, 32))
            
            if level == 2:
                final_helpers.write_message(screen, f'Type "{health_spell}" to regenerate health! ({spells_remain}/2 spells remaining)', WIDTH/2, 1*TS, 40, (218, 165, 32))

            elif level == 3:
                final_helpers.write_message(screen, f'{spells_remain2}/3 "{health_spell}"', WIDTH/2, 1*TS, 40, (218, 165, 32))
                current_time = pygame.time.get_ticks()
                time_passed = current_time - expecto_start_time

                if time_passed < expecto_cooldown:
                    seconds_remaining = (expecto_cooldown - time_passed + 999) // 1000
                    countdown_text = f"Expecto Patronum: {seconds_remaining}s"
                    text_color = (220, 50, 50)
                else:
                    countdown_text = "Expecto Patronum: READY!"
                    text_color = (50, 220, 50)

                final_helpers.write_message(screen, countdown_text, WIDTH // 2, 2*TS, 30, text_color)
           
            elif level == 4:
                final_helpers.write_message(screen, f'{spells_remain3}/3 "{health_spell}"', WIDTH/2, 1*TS, 40, (218, 165, 32))
                current_time = pygame.time.get_ticks()
                time_passed = current_time - sheild_start_time
                if time_passed < sheild_cooldown:
                    seconds_remaining = (sheild_cooldown - time_passed + 999) // 1000
                    countdown_text = f"Protego: {seconds_remaining}s"
                    text_color = (220, 50, 50) 
                else:
                    countdown_text = "Protego: READY!"
                    text_color = (50, 220, 50) 
                final_helpers.write_message(screen, countdown_text, WIDTH // 2, 2*TS, 30, text_color)
            
            #check tick-based spawning and attack timers
            now = pygame.time.get_ticks()

            if level == 1 and ghosts_spawned < num_ghosts and now - last_ghost_spawn >= ghost_interval:
                randspell = random.randint(1, 10)
                ghost = Ghost(spell_num=randspell)
                ghosts.append(ghost)
                ghosts_spawned += 1
                last_ghost_spawn = now

            if level == 2 and now - last_snake_attack >= snake_interval:
                final_helpers.make_noise('snake_hiss.mp3')
                snake.attack()
                harry.hurt()
                harry.health -= 1
                score -= 100
                last_snake_attack = now

            if level == 4 and now - last_vold_attack >= vold_interval:
                final_helpers.make_noise('avada.mp3')
                voldemort.attack()
                if harry.sheild == False:
                    harry.hurt()
                    harry.health -= 1
                    score -= 100
                else:
                    voldemort.hurt()
                last_vold_attack = now

            if level == 3 and dements_spawned < 10 and now - last_dement_spawn >= dement_interval:
                randlocationx = random.randint(50, 1100)
                randlocationy = random.randint(100, 400)
                randlocdetermine = random.randint(1, 2)
                randlocdetermine2 = random.randint(1, 6)
                randspeed = random.randint(2, 5)
                
                if randlocdetermine2 == 1:
                    dement = Dementor(-200, randlocationy, randspeed)
                else:
                    if randlocdetermine == 1:
                        dement = Dementor(randlocationx, -200, randspeed)
                    else: 
                        dement = Dementor(1100, randlocationy, randspeed)
                
                dements.append(dement)
                dements_spawned += 1
                last_dement_spawn = now

            events = pygame.event.get()
            
            for e in events:
                if e.type == pygame.QUIT:
                    print('Exiting')
                    playing = False
                    inloop = False
                    
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_1:
                        info_screen = True
                            
                    if e.key == pygame.K_RETURN:
                        if (text.lower()).strip() == "hermione":
                            final_helpers.make_noise("hello_hermione.mp3")
                            harry.hermione = True
                            harry.ron = False
                            harry.harry = False
                            text = ""
                        if (text.lower()).strip() == "ron":
                            final_helpers.make_noise("Ron_Weasley.mp3")
                            harry.ron = True
                            harry.hermione = False
                            harry.harry = False
                            text = ""
                        if (text.lower()).strip() == "harry":
                            final_helpers.make_noise("harryyy1.mp3")
                            harry.harry = True
                            harry.ron = False
                            harry.hermione = False
                            text = ""
                        
                        if level == 6:
                            name = text
                            
                        if level == 1:
                            for i in range(len(ghosts)):
                                if (text.lower()).strip() == ghosts[i].spell:
                                    harry.shoot()
                                    ghosts[i].die()
                                    score += 200
                                    text = ""
                                    death_count += 1
                                    
                        elif level == 2:
                            current_time = pygame.time.get_ticks()
                            
                            if text.lower() == snake.spell:
                                harry.shoot()
                                snake.health -= 1
                                score += 100
                                snake.hurt()
                                text = ""
                                
                                if snake.health <= 0 and not level_transitioning and level == 2:
                                    snake.done = True
                                    level_transitioning = True
                                    transition_start_time = pygame.time.get_ticks()
                                    next_level = 3
                            
                            if harry.health < 5 and spells_remain > 0:
                                if text.lower() == health_spell:
                                    harry.health += 1
                                    spells_remain -= 1
                                    text = ""
                            else:
                                if text.lower() == health_spell:
                                    if harry.health >= 5:
                                        error_start_time = current_time
                                        final_helpers.write_message(screen, 'Health is full!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""
                                    elif spells_remain <= 0:
                                        final_helpers.write_message(screen, 'All spells used up!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""
                                        
                        elif level == 3:
                            current_time = pygame.time.get_ticks()

                            if current_time - expecto_start_time >= expecto_cooldown:
                                if text.lower() == "expecto patronum":
                                    expecto_start_time = current_time
                                    final_helpers.make_noise('expecto_patronum.mp3')
                                    harry.shoot()
                                    text = ""
                                    for dement in dements:
                                        dement.die()
                                        score += 200
                                        text = ""
                                        dement_death_count += 1
                                    dements_spawned = 0
                                    
                                    if num_dementors == 0 and not level_transitioning and level == 3:
                                        level_transitioning = True
                                        transition_start_time = pygame.time.get_ticks()
                                        next_level = 4

                            if harry.health < 5 and spells_remain2 > 0:
                                if text.lower() == health_spell:
                                    harry.health += 1
                                    spells_remain2 -= 1
                                    text = ""
                            else:
                                if text.lower() == health_spell:
                                    if harry.health >= 5:
                                        final_helpers.write_message(screen, 'Health is full!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""
                                    elif spells_remain2 <= 0:
                                        final_helpers.write_message(screen, 'All spells used up!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""
                                    
                        elif level == 4:
                            current_time = pygame.time.get_ticks()
                            if text.lower() == voldemort.spell:
                                harry.shoot()
                                voldemort.health -= 1
                                score += 100
                                voldemort.hurt()
                                text = ""
                            
                            if current_time - sheild_start_time >= sheild_cooldown:
                                if text.lower() == "protego":
                                    sheild_start_time = current_time
                                    final_helpers.make_noise('expelliarmus_wand.mp3')
                                    harry.shoot()
                                    harry.sheild = True
                                    text = ""
                            
                            if voldemort.health <= 0 and not level_transitioning and level == 4:
                                voldemort.done = True
                                level_transitioning = True
                                transition_start_time = pygame.time.get_ticks()
                                next_level = 6
                            
                            if harry.health < 5 and spells_remain3 > 0:
                                if text.lower() == health_spell:
                                    harry.health += 1
                                    spells_remain3 -= 1
                                    text = ""
                            else:
                                if text.lower() == health_spell:
                                    if harry.health >= 5:
                                        final_helpers.write_message(screen, 'Health is full!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""
                                    elif spells_remain3 <= 0:
                                        final_helpers.write_message(screen, 'All spells used up!', WIDTH/2, 2*TS, 40, (218, 165, 32))
                                        text = ""               
                        
                    if e.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                        
                    elif e.unicode.isalpha() or e.unicode == " ":
                        text += e.unicode
            
            if harry.sheild and pygame.time.get_ticks() - sheild_start_time >= 5000:
                harry.sheild = False
                
            for i in range(0,harry.health):
                screen.blit(hearts[i], (i*20+100,3))
                
            if level == 2:   
                for i in range(0,snake.health):
                    screen.blit(snake_hearts[i], (i*20+775,290))
            
            if level == 4:   
                for i in range(0,voldemort.health):
                    screen.blit(vold_hearts[i], (i*20+775,280))        
                    
            harry.idle()
            snake.idle()
            voldemort.idle()
            for ghost in ghosts:
                ghost.idle()
                
            for dement in dements:
                dement.idle() 
            
            for ghost in ghosts:
                if ghost.x <= 280:
                    harry.hurt()
                    harry.health -= 1
                    score -= 100
                    ghost.done = True
                    death_count += 1
                ghost.update(screen)
                
            for dement in dements:
                if dement.rect.colliderect(harry.rect):
                    harry.hurt()
                    harry.health -= 1
                    score -= 100
                    dement.done = True
                dement.update(screen)
                
            if level == 2:
                snake.update(screen)
                
            if level == 4:
                voldemort.update(screen)
            
            if harry.dead == False:
                harry.draw(screen)
            else:
                game_over = True
                level_transitioning = True
                
            for ghost in ghosts:
                if ghost.done == False:
                    ghost.draw(screen)
                else:
                    ghosts.remove(ghost)
                    
            for dement in dements:
                if dement.done == False:
                    dement.draw(screen)
                else:
                    dements.remove(dement)
                    
            if level == 2 and snake.done == False:
                snake.draw(screen)
            
            if level == 4 and voldemort.done == False:
                voldemort.draw(screen)
            
            clock.tick(60)
            pygame.display.flip()
            
            if death_count >= num_ghosts and not level_transitioning and level == 1:
                level_transitioning = True
                transition_start_time = pygame.time.get_ticks()
                next_level = 2
                
            if dement_death_count >= num_dementors and not level_transitioning and level == 3:
                level_transitioning = True
                transition_start_time = pygame.time.get_ticks()
                next_level = 4
                
            if level_transitioning:
                transitioning_screen = True
                text = ""

                if game_over == True:
                    level = 6
                
                is_end_screen = (level == 4)
                
                levelup_fps = [
                    f"project screens/{level}levelup_screen(1).jpg",
                    f"project screens/{level}levelup_screen(2).jpg",
                    f"project screens/{level}levelup_screen(3).jpg"
                ]  
                levelup_images = [
                    final_helpers.background(levelup_fps[0], 0.4),
                    final_helpers.background(levelup_fps[1], 0.4),
                    final_helpers.background(levelup_fps[2], 0.4)
                ]
                
                while transitioning_screen and playing:
                    for e in pygame.event.get():
                        if e.type == pygame.QUIT:
                            playing = False
                            inloop = False
                            transitioning_screen = False
                        
                        if e.type == pygame.KEYDOWN:
                            if is_end_screen:
                                if e.key == pygame.K_RETURN:
                                    name = text.strip() if text.strip() else "Wizard"
                                    with open(filename, "a") as file_object:
                                        file_object.write(f"{name} {score}\n")
                                    transitioning_screen = False
                                elif e.key == pygame.K_BACKSPACE:
                                    text = text[:-1]
                                elif e.unicode.isalpha() or e.unicode == " ":
                                    text += e.unicode
                            else:
                                if e.key == pygame.K_RETURN:
                                    transitioning_screen = False
                                    info_screen = True
                                    
                    current_tick = pygame.time.get_ticks()
                    if current_tick - frame_timer >= frame_interval:
                        current_frame = (current_frame + 1) % len(levelup_images)
                        frame_timer = current_tick
                    
                    screen.blit(levelup_images[current_frame], (0, 0))
                    
                    if level == 1:
                        final_helpers.write_message(screen, f"{score}", 490, 310, 40, (218, 165, 32))
                        final_helpers.write_message(screen, f"{num_ghosts}", 650, 250, 40, (218, 165, 32))
                    elif level == 2:
                        final_helpers.write_message(screen, f"{score}", 490, 310, 40, (218, 165, 32))
                        final_helpers.write_message(screen, "1", 650, 250, 40, (218, 165, 32))
                    elif level == 3:
                        final_helpers.write_message(screen, f"{score}", 490, 310, 40, (218, 165, 32))
                        final_helpers.write_message(screen, f"{num_dementors}", 650, 250, 40, (218, 165, 32))
                    elif level == 6:
                        final_helpers.write_message(screen, f"{score}", 490, 310, 40, (218, 165, 32))
                    elif is_end_screen:
                        final_helpers.write_message(screen, f"{score}", 720, 350, 40, (218, 165, 32))
                        final_helpers.write_message(screen, text if text else "-", WIDTH/2 + 200, 4*TS + 50, 40, (218, 165, 32))

                    pygame.display.flip()
                    clock.tick(60)
                    await asyncio.sleep(0)
                
                if is_end_screen and inloop:
                    leaderboard_img = final_helpers.background("project screens/6info.jpg", 0.39)
                    leaderboard_img = pygame.transform.scale(leaderboard_img, (WIDTH, HEIGHT))
                    
                    saved_scores = []
                    try:
                        with open(filename, "r") as file_object:
                            for line in file_object:
                                if line.strip():
                                    player_name, player_score = line.strip().rsplit(" ", 1)
                                    saved_scores.append((int(player_score), player_name))
                    except FileNotFoundError:
                        saved_scores = []
                    
                    saved_scores.sort(reverse=True)
                    showing_leaderboard = True
                    
                    while showing_leaderboard and playing:
                        for e in pygame.event.get():
                            if e.type == pygame.QUIT:
                                showing_leaderboard = False
                                playing = False
                                inloop = False
                            if e.type == pygame.KEYDOWN:
                                if e.key == pygame.K_SPACE or e.key == pygame.K_RETURN:
                                    showing_leaderboard = False
                        
                        screen.blit(leaderboard_img, (0, 0))
                        y_pos = 247
                        for player_score, player_name in saved_scores[:5]:
                            final_helpers.write_message(screen, f"{player_name} {player_score}", WIDTH/2, y_pos, 35, (200, 0, 0))
                            y_pos += 40
                        
                        pygame.display.flip()
                        clock.tick(60)
                        await asyncio.sleep(0)
                    
                    playing = False
                    level_transitioning = False
                    text = ""
                
                elif level == 6 and inloop:
                    playing = False
                    level_transitioning = False
                    text = ""
                
                elif inloop:
                    level = next_level
                    level_transitioning = False
                    text = ""
                    info_image, levelup_images, level_screen = final_helpers.load_level_assets(level)
                    
                    if level == 2:
                        ghosts.clear()
                        ghosts_spawned = 0
            
            await asyncio.sleep(0)
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())