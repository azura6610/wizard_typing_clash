Markdown
# Wizard Typing Clash!

## Description
A 4-level Harry Potter–themed typing combat game built in Python. Cast spells by typing the incantations that appear on screen to fend off ghosts, battle the Basilisk, banish Dementors, and defeat Voldemort in a final wizard duel.

## Screenshot
![Gameplay Screenshot](gameintro.png)

## How to Play

### General Rules & Controls
- **Cast Spells:** Type the spell prompts shown on screen using your keyboard (capitalization and spaces do not matter).
- **Dismiss Instructions:** Press **Spacebar** to exit any level's *How to Play* screen.
- **Health:** If your health reaches `0`, it's **Game Over**.
- **Run the Game:** Open `final_project.py` in **Thonny**.
- **Change your Character:** Try typing different character **names**!
- [Play Wizard Typing Clash in Your Browser](https://azura6610.github.io/wizard_typing_clash/)  (Very slow currently)

### Level-by-Level Guide

#### Level 1: Ghosts
- Type the spells appearing above the ghosts' heads to defeat them and earn points.
- Don't let ghosts reach you, or you will lose points.
- Defeat all ghosts to advance to Level 2.
![Level 1 Gameplay Screenshot](level1.png)

#### Level 2: The Basilisk
- Type the spells appearing above the Basilisk's head to deal damage.
- The Basilisk attacks every **10 seconds**.
- Type the healing spell shown at the top of the screen to regenerate health *(limited to 2 uses per level)*.
- Complete all required spells to defeat the Basilisk and move on.
![Level 2 Gameplay Screenshot](level2.png)

#### Level 3: Dementors
- Type `Expecto Patronum` to banish all Dementors currently on screen.
- **Cooldown:** You can only cast `Expecto Patronum` once every **10 seconds**, so wait for a group of Dementors to gather before casting.
- You lose health if Dementors get too close. Defeat them all to reach the final level.
![Level 3 Gameplay Screenshot](level3.png)

#### Level 4: Voldemort
- Type the spells appearing above Voldemort's head to hurt him.
- Voldemort attacks every **5 seconds**.
- Type `Protego` every **10 seconds** to activate a protective shield.
- Defeat Voldemort before your health drops to `0` to win the game!
![Level 4 Gameplay Screenshot](level4.png)

#### EW200 Elements Used - GRADE OFF OF final_project.py - Total: 55
- Keyboard King (2): typing for each level 
- Tiler (2): Used tiles to size background/ make grid
- Sound Blaster (2): sounds when change character/shoot/enemies attack
- Level Up (4): levels 1-4 with increasing difficulty 
- Healthy Eater (4): by typing reparo can regenerate health/ protego gives sheild
- Looking Weak (4): players have animation for when hurt/ same with enemies
- Points-R-Us(2): score in top left
- Over Achiever(4): there is a file with a leaderboard and scores from past plays
- Physical(4): dementors float down and towards player
- Tricky Trig(4): used trig to make dementors always face harry and move at an angle towards him
- Terminator(4): dementors/ghosts
- Helping Hand(3): helped Lena, Lily, and others/ showed many comments on work
- Textual(2): text changes with a countdown 
- Shifting Screens(2): Have screens between levels/at game over/leaderboard
- Tick Tock(2): used time for spawning enemies and for frames in animations and for powerup cooldowns
- Fancy Fonts(1): Used the basic harry potter font
- Muzak(2): Hedwig's theme plays in the background the whole time
- Great Graphics(3): appears with main character and all enemies/ all have animations
- Extra: tried to make a website where game can be played through the browser
- Extra: easter egg where you can change character skins

#### Note for grading- look at the final_project.py not main.py because main.py was altered to try to get the link to work and contains elements that are not only my own ####
