#final project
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

#music needs to be initialized from pygame and will always play music in the background
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("Harry_Potter_-_Theme_Song_(mp3.pm).mp3")
pygame.mixer.music.set_volume(1)
pygame.mixer.music.play(-1)

inloop = True #overall game loop so can replay when die or finish

while inloop:
    
    for e in pygame.event.get():
                    
        if e.type == pygame.QUIT:
            pygame.quit()
            inloop = 0 #exits game and playing loop
            
    screen = pygame.display.set_mode((WIDTH, HEIGHT)) #start with black screen

    level = 1 #level starts at one (1-4)
    
    

    #initial background images for welcome screen/ multiple bc moves
    welcome_fps= [r"project screens/welcome(1).jpg", r"project screens/welcome(2).jpg", r"project screens/welcome(3).jpg" ]   #different file path for each frame bc each saved as jpg 
    welcome_images = [final_helpers.background(welcome_fps[0], 0.4), final_helpers.background(welcome_fps[1], 0.4), final_helpers.background(welcome_fps[2], 0.4)] #background method called 3 times using each fp
    
    info_image, levelup_images, level_screen = final_helpers.load_level_assets(level) #these are the sceens for when each level changes and instructions and backgrouns- see helpers file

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
        heart=final_helpers.make_heart()
        hearts.append(heart)
       
    for i in range(1,6): #makes 5 hearts for the snake 
        heart=final_helpers.make_heart()
        snake_hearts.append(heart)
        
    for i in range(1,8): #makes 7 hearts for the voldemort 
        heart=final_helpers.make_heart()
        vold_hearts.append(heart)
    
    #this is just to put in the events to make random
    rand_time = random.randint(4,7)
    rand_time2 = random.randint(1000,2000)
    
    #one for each level
    SPAWN_GHOST_EVENT = pygame.USEREVENT + 1 #events are unique and happen every few seconds depending on what I decide
    SNAKE_ATTACK_EVENT = pygame.USEREVENT + 2 #the +2 makes it a different event id
    SPAWN_DEMENT_EVENT = pygame.USEREVENT + 3
    VOLD_ATTACK_EVENT = pygame.USEREVENT + 4
    
    
    pygame.time.set_timer(SPAWN_GHOST_EVENT, rand_time*1000) # make ghosts only appear every 3 secs
    pygame.time.set_timer(SNAKE_ATTACK_EVENT, 10000) #snake attack every 10 seconds
    pygame.time.set_timer(SPAWN_DEMENT_EVENT, rand_time2) # make dementors only appear every rand secs
    pygame.time.set_timer(VOLD_ATTACK_EVENT, 7000) #voldemort will attack every 7 secs
    
    #text input
    text = ""
    name = ""
    
    #booleans to control game logic/loops
    playing = True
    starting_screen = True
    info_screen = False
    game_over = False
    intro = True #assume player needs into

    #controls animation for welcome screen
    clock = pygame.time.Clock() #need to make things look animated
    current_frame = 0 #start at first motion frame
    frame_timer = pygame.time.get_ticks() #gets ticks to use 
    frame_interval = 200 #controls speed of animation
    
    #for level 1
    num_ghosts = 10
    ghosts_spawned = 0
    death_count = 0
    
    #for level 3 to initialize dementors
    num_dementors = 30
    dements_spawned =0
    dement_death_count = 0
    expecto_cooldown = 10000  # 10,000 milliseconds = 10 seconds
    expecto_start_time = -expecto_cooldown
    
    #for level 4 sheild
    sheild_cooldown = 10000
    sheild_start_time = -sheild_cooldown
    

    #screen for level change
    level_transitioning = False
    transition_start_time = 0
    transition_delay = 1000
    next_level = 1
    
    #for health spells
    spells_remain = 2
    spells_remain2= 3
    spells_remain3= 3
    
    health_spell = "reparo"
    

    #logic for inner loop so that game can be replayed/everything above this in the inloop only is set once per game 
    #game loop 
    while playing:
                
        #initial game screen 
        while starting_screen: #loop so screen stays while typing
                
            for e in pygame.event.get():
                    
                if e.type == pygame.QUIT:
                    pygame.quit()
                    playing = 0 #exits game and playing loop
                    inloop = 0
                    
               #if e.type == pygame.MOUSEMOTION:
                    #print(e.pos) #for us to check locations of mouse on screen
                    
                if e.type == pygame.KEYDOWN: #typing is keydown type
                    if e.key == pygame.K_RETURN: #makes it so can delete
                        starting_screen = False
                        print("Enter pressed!")
                        info_screen = True
                        
            #here is where we do the idle movement on the welcome screen          
            current_tick = pygame.time.get_ticks() #looked this up but gets the tick we are on
            if current_tick - frame_timer >= frame_interval: #checking if the ticks are in our interval
                current_frame = (current_frame +1) % len(welcome_images) #keeps the frames in a loop in our list length so will move through the three images
                frame_timer = current_tick #change the frame timer back
            
            screen.blit(welcome_images[current_frame], (0,0)) #blit using the current frame so they will appear to change
            pygame.display.flip()
            
            clock.tick(60) #controls fps/ looked up
            
        while info_screen: #loop so screen stays while typing
                
            for e in pygame.event.get():
                    
                if e.type == pygame.QUIT:
                    pygame.quit()
                    playing = 0 #exits game and playing loop
                    inloop = 0
                    
                #if e.type == pygame.MOUSEMOTION:
                    #print(e.pos) #for us to check locations of mouse on screen
                    
                if e.type == pygame.KEYDOWN: #typing is keydown type
                    if e.key == pygame.K_SPACE: #makes it so can delete
                        info_screen = False
                        
    
            
            screen.blit(info_image, (0,0)) #blit using the current frame so they will appear to change
            pygame.display.flip()
            
        
        #main game now
        
        #gets level background for current level
        final_helpers.get_level_background(level, screen, score)

        #makes blanks appear when typing 
        final_helpers.write_message(screen, text if text else "-", WIDTH/2, 6*TS, 40, (218, 165, 32)) #writes as player writes on the screen in yellow to see input (if no txt in ammotxt string then display _)
        
        #special instructions at the top of the screen for each level after level 1 bc have add ons
        if level == 2:
            final_helpers.write_message(screen, f'Type "{health_spell}" to regenerate health! ({spells_remain}/2 spells remaining)', WIDTH/2, 1*TS, 40, (218, 165, 32))

        elif level == 3:
        
            final_helpers.write_message(screen, f'{spells_remain2}/3 "{health_spell}"', WIDTH/2, 1*TS, 40, (218, 165, 32))
            
            #this level invovles a cooldown after the spell is typed (10 secs) so uses ticks passed 
            current_time = pygame.time.get_ticks()
            time_passed = current_time - expecto_start_time #so starts ticking and compares to start time

            if time_passed < expecto_cooldown:
            #looked up how to use Ceil so it counts down more cleanly
                seconds_remaining = (expecto_cooldown - time_passed + 999) // 1000
                countdown_text = f"Expecto Patronum: {seconds_remaining}s"
                text_color = (220, 50, 50)#is red while recharging
            else:
                countdown_text = "Expecto Patronum: READY!"
                text_color = (50, 220, 50) #green when ready

            
            final_helpers.write_message(screen, countdown_text, WIDTH // 2, 2*TS, 30, text_color) #this is what actually writes it on the screen throughout the game loop
       
       
        elif level == 4:
            #see level 3 description of cool down 
            final_helpers.write_message(screen, f'{spells_remain3}/3 "{health_spell}"', WIDTH/2, 1*TS, 40, (218, 165, 32))
            current_time = pygame.time.get_ticks()
            time_passed = current_time - sheild_start_time
            #same logic as level 3
            if time_passed < sheild_cooldown:
                seconds_remaining = (sheild_cooldown - time_passed + 999) // 1000
                countdown_text = f"Protego: {seconds_remaining}s"
                text_color = (220, 50, 50) 
            else:
                countdown_text = "Protego: READY!"
                text_color = (50, 220, 50) 
            final_helpers.write_message(screen, countdown_text, WIDTH // 2, 2*TS, 30, text_color)
            
        #get our events for everything spawning/attacking
        events = pygame.event.get()
            #check for a quit event
        
        for e in events:
                #quits
            if e.type == pygame.QUIT: #makes sure can still hit the x (should be redundent)
                print('Exiting')
                playing = 0
                inloop = 0
                
            if e.type == SPAWN_GHOST_EVENT: #if it is time for ghost to spawn this happens
                if level == 1 and ghosts_spawned < num_ghosts: #makes sure stays in correct number 
                    randspell = random.randint(1,10) #want different spell each time
                    ghost = Ghost(spell_num = randspell)
                    ghosts.append(ghost)
                    ghosts_spawned += 1 #adds them to list to keep track
                    
            if e.type == SNAKE_ATTACK_EVENT:
                if level == 2: #only want this to happen if on level two so its not always hissing
                    final_helpers.make_noise('snake_hiss.mp3') #noise
                    snake.attack() #see snake file but is for the animation mainly
                    harry.hurt() #for animiation
                    harry.health-=1
                    score -=100
                    
            if e.type == VOLD_ATTACK_EVENT:
                #see snake_attack event bc almost same 
                if level == 4:
                    final_helpers.make_noise('avada.mp3')
                    voldemort.attack()
                    if harry.sheild == False:
                        harry.hurt()
                        harry.health-=1
                        score -=100
                    else:
                        voldemort.hurt()
                    
            if e.type == SPAWN_DEMENT_EVENT:
                #similar to spawn ghost event but wanted random locations across the screen and speeds
                if level == 3 and dements_spawned < 10: #only 10 at once max
                    randlocationx = random.randint(50,1100)
                    randlocationy = random.randint(100,400)
                    randlocdetermine = random.randint(1,2)
                    randlocdetermine2 = random.randint(1,6)
                    
                    randspeed = random.randint(2,5) #dementor speeds random
                    
                    if randlocdetermine2 == 1:
                        dement = Dementor(-200, randlocationy, randspeed)
                        
                    else:
                        if randlocdetermine == 1: #controls randomization 
                            dement = Dementor(randlocationx, -200, randspeed)
                        else: 
                            dement = Dementor(1100, randlocationy, randspeed)
                    
                        
                    dements.append(dement) #again add to list
                    dements_spawned += 1
                
            if e.type == pygame.KEYDOWN: #this is for everytime you type
                if e.key == pygame.K_1:
                        info_screen = True
                        
                if e.key == pygame.K_RETURN: #starting with once a player preses return
                    #first sees if they type a character name to change skin # see potter class for more details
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
                    
                    #this is to record name for the leader board later/ignore
                    if level == 6:
                        name = text
                        
                    #sees if you enter ghost spells for level one
                    if level ==1:
                        for i in range(len(ghosts)):
                            if (text.lower()).strip() == ghosts[i].spell:
                                harry.shoot()
                                ghosts[i].die()
                                score += 200
                                text = ""
                                death_count +=1
                                
                    #sees if you type snake spells for level 2 or type health spell
                    elif level == 2:
                        current_time = pygame.time.get_ticks()
                        
                        if text.lower() == snake.spell:
                            harry.shoot()
                            snake.health-=1
                            score += 100
                            snake.hurt()
                            text = ""
                            
                            if snake.health <= 0 and not level_transitioning and level ==2:
                                snake.done = True
                                level_transitioning = True
                                transition_start_time = pygame.time.get_ticks()
                                next_level = 3
                        
                        #here is helath spell part/ makes sure meet criteria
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
                        current_time = pygame.time.get_ticks() #for expecto patronum

                        #check if 10 secs have passed since the last cast
                        if current_time - expecto_start_time >= expecto_cooldown:
                            
                            if text.lower() == "expecto patronum": #if you type it then kill all dements on screen
                    
                                expecto_start_time = current_time  #reset the 10 sec timer
                                final_helpers.make_noise('expecto_patronum.mp3') #sound effect on cast
                                harry.shoot()
                                
                                text = ""
                                for dement in dements:
                                    dement.die()
                                    score += 200
                                    text = ""
                                    dement_death_count +=1
                                dements_spawned = 0
                                
                                if num_dementors == 0 and not level_transitioning and level ==3:
                                    level_transitioning = True
                                    transition_start_time = pygame.time.get_ticks()
                                    next_level = 4
                        #same health spell logic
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
                        #mainly to check if type coldemot spell and for shield
                        current_time = pygame.time.get_ticks()
                        if text.lower() == voldemort.spell:
                            harry.shoot()
                            voldemort.health-=1
                            score += 100
                            voldemort.hurt()
                            text = ""
                        
                        #same as expecto patronum basically
                        if current_time - sheild_start_time >= sheild_cooldown:
                            
                                
                            if text.lower() == "protego":
                    
                                sheild_start_time = current_time  # reset timer
                                final_helpers.make_noise('expelliarmus_wand.mp3')#sound effect
                                harry.shoot()
                                harry.sheild = True
                                text = ""
                        
                        #same health logic as before 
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
                                
                        
                    
                #lets players delete what they have typed
                if e.key == pygame.K_BACKSPACE: #makes it so can delete
                    text = text[:-1] #strings are lists so can do this method to get from the beggining to the 2nd to last string
                    
                elif e.unicode.isalpha() or e.unicode == " ": # checks if types a letter
                    text += e.unicode #unicode is the value typed and it is added to the end of the string
        
        #for sheild to not lost long (5 secs)
        if harry.sheild and pygame.time.get_ticks() - sheild_start_time >= 5000:
            harry.sheild = False
            
            
        #blits harry and snakes and voldemorts health onto screen (hearts) but only blits if they have the health 
        for i in range(0,harry.health):
            screen.blit(hearts[i], (i*20+100,3))
            
        if level == 2:   
            for i in range(0,snake.health):
                screen.blit(snake_hearts[i], (i*20+775,290))
        
        if level == 4:   
            for i in range(0,voldemort.health):
                screen.blit(vold_hearts[i], (i*20+775,280))        
                
        #they will have idle animations when sitting still or doing things
        harry.idle() #idle animation for harry potter
        snake.idle()
        voldemort.idle()
        for ghost in ghosts:
            ghost.idle()
            
        for dement in dements:
            dement.idle() 
        
        #goes through all ghosts and sees if they are close enough to harry to remove health 
        for ghost in ghosts:
            if ghost.x <= 280:#where harry is on x plane
                harry.hurt() #harry hurt animation when hit
                harry.health -=1
                score -=100
                ghost.done = True
                death_count +=1
            ghost.update(screen)
            
        #sees if the dementors hit harry 
        for dement in dements:
            if dement.rect.colliderect(harry.rect):
                harry.hurt()
                harry.health -=1
                score -=100
                dement.done = True
            dement.update(screen)
            
        #just controls snake and vold updating on screen
        if level ==2:
            snake.update(screen)
            
        if level ==4:
            voldemort.update(screen)
        
        if harry.dead == False:
            harry.draw(screen) #blits him onto screen
        else:
            game_over=True
            level_transitioning = True
            
        #only draws things if they are alive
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
        
        #to refresh a bit with all the drawinf    
        clock.tick(60) #controls fps/ looked up
        pygame.display.flip()#need so everything is in front
        
        
        #this checks if we are level transitioning/ level is over for each level below
        if death_count >= num_ghosts and not level_transitioning and level ==1:
            level_transitioning = True
            transition_start_time = pygame.time.get_ticks()
            next_level = 2
            
        if dement_death_count >= num_dementors and not level_transitioning and level ==3:
            level_transitioning = True
            transition_start_time = pygame.time.get_ticks()
            next_level = 4
            
        
        #now if we are level transitioning:
        if level_transitioning:
            transitioning_screen = True
            text = "" #clears any typing there

            #if player died then level goes to six
            if game_over == True:
                level = 6
            
            #if they beat the game they go to the leaderboard
            is_end_screen = (level == 4)
            
            #all the screens after the level is complete are below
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
            
            while transitioning_screen: #if they are between levels 
                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        pygame.quit()
                        playing = 0
                        inloop = 0
                        transitioning_screen = False
                    
                    if e.type == pygame.KEYDOWN:
                        #basically if they beat the game this is how they will input initials(similar to other text entry in game except if they leave it blank it will ato be wizard)
                        if is_end_screen:
                            
                            if e.key == pygame.K_RETURN:
                                name = text.strip() if text.strip() else "Wizard"
                                
                                with open(filename, "a") as file_object: #writes it onto out file so we can get next time and print on board
                                    file_object.write(f"{name} {score}\n")
                                transitioning_screen = False
                            
                            elif e.key == pygame.K_BACKSPACE:#can delete
                                text = text[:-1]
                            
                            elif e.unicode.isalpha() or e.unicode == " ":
                                text += e.unicode
                        
                        #these are normal level transitions (not over)
                        else:
                            if e.key == pygame.K_RETURN:
                                transitioning_screen = False
                                info_screen = True
                                
                #makes them animated like the welcome screen
                current_tick = pygame.time.get_ticks()
                if current_tick - frame_timer >= frame_interval:
                    current_frame = (current_frame + 1) % len(levelup_images)
                    frame_timer = current_tick
                
                screen.blit(levelup_images[current_frame], (0, 0))
                
                #after each level prints scores and number of enemies defeated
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
                    # Show the name live as the player types it
                    final_helpers.write_message(screen, f"{score}", 720, 350, 40, (218, 165, 32))
                    final_helpers.write_message(screen, text if text else "-", WIDTH/2 + 200, 4*TS + 50, 40, (218, 165, 32))

                pygame.display.flip()
                clock.tick(60)
            
            #after you enter scores it shows the board and exits back to the welcome again so can replay
            if is_end_screen and inloop:
                leaderboard_img = final_helpers.background("project screens/6info.jpg", 0.39)
                leaderboard_img = pygame.transform.scale(leaderboard_img, (WIDTH, HEIGHT))
                
                #gets all scores saved on file
                saved_scores = []
                
                try: #uses try and except in case file is missing
                    with open(filename, "r") as file_object:
                        for line in file_object:
                            if line.strip():
                                player_name, player_score = line.strip().rsplit(" ", 1) #the one makes sure that someone can type a name with a space/ splits from last space
                                saved_scores.append((int(player_score), player_name)) #appends to list to be printed on 
                except FileNotFoundError:
                    saved_scores = []
                
                saved_scores.sort(reverse = True)#will put them in order so will have highest first 
                
                showing_leaderboard = True
                
                while showing_leaderboard: #leaderboard screen
                    for e in pygame.event.get():
                        if e.type == pygame.QUIT:
                            pygame.quit()
                            showing_leaderboard = False
                            playing = 0
                            inloop = 0
                        if e.type == pygame.KEYDOWN:
                            #if they press space they will restart the game
                            if e.key == pygame.K_SPACE or e.key == pygame.K_RETURN:
                                showing_leaderboard = False
                    
                    screen.blit(leaderboard_img, (0, 0))
                    
                    #draws scores on board
                    y_pos = 247
                    for player_score, player_name in saved_scores[:5]:
                        final_helpers.write_message(screen, f"{player_name} {player_score}", WIDTH/2, y_pos, 35, (200, 0, 0))
                        y_pos += 40
                    
                    pygame.display.flip()
                    clock.tick(60)
                
                #restarts game 
                playing = 0
                level_transitioning = False
                text = ""
            
            #this is for normal level changes and for when you die
            elif level == 6 and inloop:#this is when you die aka level 6 u can restart
                playing = 0
                level_transitioning = False
                text = ""
            
            elif inloop: #this is normal 
                level = next_level
                level_transitioning = False
                text = ""
                info_image, levelup_images, level_screen = final_helpers.load_level_assets(level)
                
                if level == 2:
                    ghosts.clear()
                    ghosts_spawned = 0

pygame.quit()