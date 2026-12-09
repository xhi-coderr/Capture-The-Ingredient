# Player's goal: Reach the kitchen with 2 dishes and 0 forks

dishes = 0
valid_dishes = ['bowl', 'plate', 'spoon'] # Adjust to match your game's dish names

def at_kitchen():
        def scan_forkpath():

                while not at_kitchen():
                        look = scan_forkpath()

# 1. Check for dishes on the left (only if we still need more)
if look['left'] in valid_dishes and dishes < 2:
        turn_left()
        move()
        pick_up()
        dishes += 1
        # Turn around and return to the main path
        turn_left()
        turn_left()
        move()
        turn_left()
        # 2. Check for dishes on the right
if look['right'] in valid_dishes and dishes < 2:
        turn_right()
        move()
        pick_up()
        dishes += 1
        # Turn around and return to the main path
        turn_right()
        turn_right()
        move()
        turn_right()
        
# 2. Avoid forks if they appear on the path ahead
elif look['ahead'] == 'fork':
        if look['left'] == 'path':
                turn_left()
                move()
        elif look['right'] == 'path':
                turn_right()
                move()
        else:
                move()
