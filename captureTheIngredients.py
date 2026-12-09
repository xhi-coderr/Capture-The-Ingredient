#the starting inventory
inventory = []
player = {
    "name": " ",
    "cereal": " "
}


# --- BRANCH 1: LEFT PATH (Hunting for the Bowl) ---
def left_path():
    print("\nYou head left toward the cabinets.")
    choice = input("Do you check the 'top' shelf or 'bottom' drawer? ").lower()
    
    match choice:
        case "top":
            print("You found a bowl!")
            if "bowl" not in inventory:
                inventory.append("bowl")
            return True  # Survived and returning to hub
        case "bottom":
            print("Multiple pots holding boiling water fall on top of you. Game Over.")
            return False  # Player died
        case _:
            print("You hesitated and walked back to the center of the kitchen.")
            #a little spin on the "invalid response" thing
            return True


# --- BRANCH 2: RIGHT PATH (Hunting for the Spoon) ---
def right_path():
    print("\nYou head right toward the counters.")
    choice = input("Do you open the 'silverware' drawer or the 'junk' drawer? ").lower()
    
    match choice:
        case "silverware":
            print("You grabbed a clean spoon!")
            if "spoon" not in inventory:
                inventory.append("spoon")
            return True
        case "junk":
            print("You got strangled by old rubber bands. Game Over.")
            return False
        case _:
            print("You backed away from the counter.")
            return True


# --- BRANCH 3: STRAIGHT PATH (Hunting for the Cereal) ---
def straight_path():
    print("\nYou walk straight into the dark pantry.")
    choice = input("Do you reach for the 'colorful' box or the 'plain' box? ").lower()
    
    match choice:
        case "colorful":
            print(f"Score! You got the {player['favorite_cereal']}!") # you get to input your favorite cereal!
            if "cereal" not in inventory:
                inventory.append("cereal")
            return True
        case "plain":
            print("It's just plain bran flakes. You die of boredom. Game Over.") #would rather drink spoiled milk that eat bran.
            return False
        case _:
            print("It's too dark. You head back out.")
            return True


# --- MAIN HUB LOOP ---
def main():
    inventory.clear()
    player["name"] = input("What is your name? ")
    player["favorite_cereal"] = input("What is your favorite cereal? ")
    #reiteration on inventory lines

    
    alive = True

    # Keep looping as long as the player is alive AND needs more ingredients
    while alive and len(inventory) < 3:
        print("\n--- KITCHEN HUB ---")
        print("Ingredients collected:", inventory)
        direction = input("Which path do you take? (left, right, straight): ").lower()

        match direction:
            case "left":
                alive = left_path()
            case "right":
                alive = right_path()
            case "straight":
                alive = straight_path()
            case _:
                print("Invalid direction. Pick left, right, or straight, or you'll starve! ")

    # Check why the loop ended
    if alive:
        print(f"\nVICTORY! {player['name']} collected the bowl, spoon, and {player['favorite_cereal']}!") # see what i did? :D (would probably hit harder if yall weren't so good)
                                                                                                            
    else:
        print("\nBetter luck next time,", player["name"] + ".")


if __name__ == "__main__":
    main()
#I bid you adieu. Sorry about the absent graphics, missed a few pages.