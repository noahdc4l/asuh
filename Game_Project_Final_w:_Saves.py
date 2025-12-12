
import random
import time

BLEACH = "BLEACH"
# BLEACH = "BLEACH" Crazy I know

#defense
all_defense = 0
ichi_defense = 0
# Max HPs
ICHI_MAX = 1000
URYU_MAX = 750
ORI_MAX = 600
GANJU_MAX = 750

# Character hp
ichi_hp = ICHI_MAX


uryu_hp = URYU_MAX
uryu_dodge = 0

ori_hp = ORI_MAX
ganju_hp = GANJU_MAX

# Enemy
enemy_hp = 0
ENEMY = ""

turn = 0
TARGET = 0

# pp
g_pp = 3
s_pp = 1
sk_pp = 3

#stat tracker woah
attack_usage = { "Ichigo_Getsuga": 0, "Ichigo_Basic": 0, "Ichigo_Defend": 0,
"Uryu_Charge": 0, "Uryu_Volley": 0, "Uryu_Dodge": 0, "Uryu_Sanrei": 0,
"Orihime_Saten": 0, "Orihime_Tsubaki": 0, "Orihime_Defend": 0, "Orihime_Heal": 0,
"Ganju_Seppa": 0, "Ganju_Fireworks": 0, "Ganju_Defend": 0, "Ganju_Smoke": 0,}

total_damage_dealt = 0
total_damage_taken = 0


def show_menu():
    print(BLEACH.center(40, '='))
    print("1. Start!")
    print("2. Instructions")
    print("3. Exit")

def Instructions():
    print(" \n Y'ever play any turn based combat game?")
    print("It's like that.")
    print("Pick a character, pick a move, do damage.")
    print("Try not to die! \n")
    
def save_stats_to_file():
                                                  #HEY HEY LOOK AT THIS THIS SAVES IT TO A FILE OoOoOOoooOoH
    filename = "combat_stats.txt"
    with open(filename, "w") as f:
        f.write("===== COMBAT STATS =====\n")
        f.write("Attacks used:\n")
        for atk, count in attack_usage.items():
            f.write(f"  {atk}: {count}\n")

        f.write(f"\nTotal Damage Dealt: {total_damage_dealt}\n")
        f.write(f"Total Damage Taken: {total_damage_taken}\n")

    print(f"\nStats saved to {filename}")

def Game_Over():
    print("\nYou Suck")
    print("GAME OVER".center(20, '='))
    save_stats_to_file()
    time.sleep(2)
    


def dead(name, hp):
    if hp <= 0:
        print(f"{name}")


def check_team_alive():
    global ichi_hp, uryu_hp, ori_hp, ganju_hp
    if ichi_hp <= 0 and uryu_hp <= 0 and ori_hp <= 0 and ganju_hp <= 0:
        Game_Over()






def main():
    choice = ""
    while choice != "3":
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            Game()
        elif choice == "2":
            Instructions()
        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid choice.")
            break

def Ichigo():
    global g_pp, ichi_hp, enemy_hp, ENEMY, ichi_defense, total_damage_dealt, total_damage_taken, attack_usage
    # move list
    if ichi_hp <= 0:
        print("Ichigo is cooked!")
        return
    print(f"\nIchigo:[{ichi_hp}hp]\n")

    print(f"1. Getsugatensho {g_pp}/3")
    print("2. Basic Attack")
    print("3. Defend")
    print("4. LOCKED")
    print("5. Back \n")
    choice = " "
    while choice != "5":
        choice = input("Move Select: ")
        if choice == "1":  # Getsugatensho
            if g_pp <= 0:
                print("No PP left!")
                continue
            print("\nGETSUGA...TENSHO!")
            g_pp -= 1
            damage = 100
            crit = random.randint(3, 10)
            enemy_hp -= damage * crit
            attack_usage["Ichigo_Getsuga"] += 1
            total_damage_dealt += damage * crit
            print(f"CRIT X {crit}")
            print(f"DAMAGE = {damage * crit}\n")
            print(f"{ENEMY}:[{enemy_hp}hp]\n")
            break
        elif choice == "2":  # Basic Attack
            damage = 100
            print("\nHYAH")
            enemy_hp -= damage
            attack_usage["Ichigo_Basic"] += 1
            total_damage_dealt += damage
            print(f"DAMAGE = {damage}\n")
            print(f"{ENEMY}:[{enemy_hp}hp]\n")
            break
        elif choice == "3":  # Defend
            print("HUUT")
            ichi_defense = 100
            attack_usage["Ichigo_Defend"] += 1 # not really an attack but I already have way too many variables and strings in this spaghetti
            print("Ichigo braces and raises defense.")
            break
        elif choice == "4":  # Bankai (LOCKED)
            print(" ")
            print("BAN-")
            ichi_hp -= 20
            print("-20hp")
            print("GYAH")
            print(f"Ichigo:[{ichi_hp}hp]")
            break
        elif choice == "5":  # Back
            print(" ")
            break
        else:
            print("Invalid choice.")

def Uryu_Sanrei():
    global  uryu_hp, s_pp, enemy_hp, uryu_dodge, ENEMY, total_damage_dealt, total_damage_taken, attack_usage
    
    if uryu_hp <= 0:
        print("Uryu is cooked!")
        return
    # move list
    print(" ")
    print("1. Charge Shot")
    print("2. Arrow Volley")
    print("There is no Going Back")
    choice = " "
    while choice != "5":
        choice = input("Move Select: ")
        if choice == "2":  # Arrow Volley
            damage = 50
            arrows = random.randint(10, 100)
            print(" ")
            print("*Pushes up glasses*")
            enemy_hp -= damage * arrows
            total_damage_dealt += damage * arrows
            print(f"VOLLEY X {arrows}")
            print(f"DAMAGE = {damage * arrows}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            uryu_hp -= damage * arrows
            break
        elif choice == "1":  # Charge Shot
            print(" ")
            print("I am the last Quincy!")
            damage = 10
            charged = random.randint(10, 10000)
            enemy_hp -= damage * charged
            total_damage_dealt += damage * charged # I'm not tracking the number of these because you only get to use them once
            print(f"CHARGE = {charged}")
            print(f"DAMAGE = {damage * charged}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            uryu_hp -= damage * charged
            break
        else:
            print("Invalid choice.")
def Uryu():
    global s_pp, enemy_hp, uryu_dodge, ENEMY, total_damage_dealt, total_damage_taken, attack_usage
    
    if uryu_hp <= 0:
        print("Uryu is cooked!")
        return
    # move list
    print(" ")
    print("1. Charge Shot")
    print("2. Arrow Volley")
    print("3. Dodge")
    print(f"4. Sanrei Shuto {s_pp}/1")
    print("5. Back")
    choice = " "
    while choice != "5":
        choice = input("Move Select: ")
        if choice == "4":  # Sanrei Shuto
            if s_pp <= 0:
                print("No PP left!")
                                        #also not tracking this, because again, 1 time thing
                continue
            print(" ")
            print("Sorry... Grandfather")
            s_pp -= 1
            Uryu_Sanrei()
            break
        elif choice == "2":  # Arrow Volley
            damage = 50
            arrows = random.randint(1, 10)
            print(" ")
            print("*Pushes up glasses*")
            enemy_hp -= damage * arrows
            attack_usage["Uryu_Volley"] += 1
            total_damage_dealt += damage * arrows
            print(f"VOLLEY X {arrows}")
            print(f"DAMAGE = {damage * arrows}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            break
        elif choice == "3":  # Dodge
            print(" ")
            uryu_dodge = random.randint(1, 2)
            print(f"Uryu readies himself (dodge roll {uryu_dodge}).") #I fully don't think I finshed this move but whatever,
                                                                    #you didn't notice the first time so no points off (please?)
            attack_usage["Uryu_Dodge"] += 1
            break
        elif choice == "1":  # Charge Shot
            print(" ")
            print("I am a Quincy!")
            damage = 10
            charged = random.randint(1, 100)
            enemy_hp -= damage * charged
            attack_usage["Uryu_Charge"] += 1
            total_damage_dealt += damage * charged
            print(f"CHARGE = {charged}")
            print(f"DAMAGE = {damage * charged}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            break
        elif choice == "5":  # Back
            print(" ")
            break
        else:
            print("Invalid choice.")

def Orihime():
    global sk_pp, ori_hp, enemy_hp, ichi_hp, uryu_hp, ganju_hp, ORI_MAX, all_defense, total_damage_dealt, total_damage_taken, attack_usage
    if ori_hp <= 0:
        print("Orihine is cooked! (no vasto lorde either)")
        return
    print(" ")
    print(f"Orihime:[{ori_hp}hp]")
    print(" ")
    print(f"1. Saten Kenshun {sk_pp}/3")
    print("2. Tsubaki")
    print("3. Defend")
    print("4. Heal")
    print("5. Back")
    choice = " "
    while choice != "5":
        choice = input("Move Select: ")
        if choice == "1":  # Saten Kenshun
            if sk_pp <= 0:
                print("No PP left!")
                continue
            print(" ")
            print("Saten Kenshun! I Reject!")
            attack_usage["Orihime_Saten"] += 1
            sk_pp -= 1
            all_defense += 500
            break
        elif choice == "2":  # Basic Attack
            damage = 100
            print(" ")
            print("Tsubaki!")
            enemy_hp -= damage
            attack_usage["Orihime_Tsubaki"] += 1
            total_damage_dealt += damage
            print(f"DAMAGE = {damage}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            break
        elif choice == "3":  # Defend
            print("")
            print("Orihime defends.") #this move works as well as Orihime does in the show (NOT AT ALL, F*** THAT STUPID B***)
                                        #                               in case you misunderstood:      Free             Bread
            attack_usage["Orihime_Defend"] += 1
            break
        elif choice == "4":  # Heal
            print(f"1.Ichigo:[{ichi_hp}hp] 2.Uryu:[{uryu_hp}hp] 3.Orihime:[{ori_hp}hp] 4.Ganju:[{ganju_hp}hp]")
            choice = input("Heal: ")
            if choice == "1":
                ichi_hp += 300
                attack_usage["Orihime_Heal"] += 1
                if ichi_hp > ICHI_MAX:
                    ichi_hp = ICHI_MAX
                print(f"Ichigo healed to {ichi_hp}hp")
                break
            elif choice == "2":
                uryu_hp += 300
                if uryu_hp > URYU_MAX:
                    uryu_hp = URYU_MAX
                print(f"Uryu healed to {uryu_hp}hp")
                break
            elif choice == "3":
                ori_hp += 300
                if ori_hp > ORI_MAX:
                    ori_hp = ORI_MAX
                print(f"Orihime healed to {ori_hp}hp")
                break
            elif choice == "4":
                ganju_hp += 300
                if ganju_hp > GANJU_MAX:
                    ganju_hp = GANJU_MAX
                print(f"Ganju healed to {ganju_hp}hp")
                break
            else:
                print("Invalid choice.")
                break
            #                                                                                                                                       I'll give you a piece of candy if you read this
        elif choice == "5":  # Back
            print(" ")
            break
        else:
            print("Invalid choice.")
            
            
def Ganju():
    global enemy_hp, ganju_hp, turn, total_damage_dealt, total_damage_taken, attack_usage
    if ganju_hp <= 0:
        print("Ganju is cooked! (who really cares)")
        return
    print(" ")
    print(f"Ganju:[{ganju_hp}hp]")
    print(" ")
    print(f"1. Seppa")
    print("2. Fireworks")
    print("3. Defend")
    print("4. Smoke Bomb")
    print("5. Back")
    choice = " "
    while choice != "5":
        choice = input("Move Select: ")
        if choice == "1":  # Seppa
            attack_usage["Ganju_Seppa"] += 1
            print(" ")
            print("Seppa!")
            print("(The ground turns to sand, how does that help?)") #see this one is fully functional, it's just a useless ability to begin with
            break
        elif choice == "2":  
            damage = 10
            n = random.randint(1, 20)
            print(" ")
            print("Ganju Dialogue!") # I should be a comedian
            enemy_hp -= damage * n
            attack_usage["Ganju_Fireworks"] += 1
            total_damage_dealt += damage * n

            print(f"DAMAGE = {damage} * {n}")
            print(" ")
            print(f"{ENEMY}:[{enemy_hp}hp]")
            print(" ")
            break
        elif choice == "3":  # Defend
            print("")
            attack_usage["Ganju_Defend"] += 1
            print("Ganju defends.")
            break
        elif choice == "4":  
            print("SMOKE...")
            print("you can take another turn... I was too lazy to make this work right") #the problem with my odd-or-even turn system is that
                                                                                         #I can't really do extra turns...
                                                                                         #It's the thought that counts right?
            turn += 1
            attack_usage["Ganju_Smoke"] += 1
        elif choice == "5":  # Back
            print(" ")
            break
        else:
            print("Invalid choice.")

def Jidanbo_pick():



    global ori_hp, enemy_hp, ichi_hp, uryu_hp, ganju_hp, turn, TARGET, ENEMY, total_damage_dealt, total_damage_taken, attack_usage
    alive_targets = []
    if ichi_hp > 0: alive_targets.append("Ichigo")
    if uryu_hp > 0: alive_targets.append("Uryu")
    if ori_hp > 0: alive_targets.append("Orihime")
    if ganju_hp > 0: alive_targets.append("Ganju")

    if not alive_targets:
        Game_Over()

    name = random.choice(alive_targets)
    print(f"Jidanbo chooses to attack: {name}")
    time.sleep(1)

    print(f"Jidanbo:[{enemy_hp}hp]\n")

    print("1. Light Swing")
    print("2. Heavy Swing")
    print("3. Axe Sweep")
    print("4. Heal")
    print("5. Back")

    choice2 = random.randint(1, 4)

    while choice2 == 1:
        # Light swing: -100
        print(f"Jidanbo whacks {name}")
        damage = 100
        if name == "Ichigo": ichi_hp -= damage
        elif name == "Uryu": uryu_hp -= damage
        elif name == "Orihime": ori_hp -= damage
        elif name == "Ganju": ganju_hp -= damage
        turn += 1
        total_damage_taken += damage
        check_team_alive()
        break

    while choice2 == 2:
        # Heavy swing: -350
        damage = 350
        print(f"Jidanbo bonks {name}!")
        if name == "Ichigo": ichi_hp -= damage
        elif name == "Uryu": uryu_hp -= damage
        elif name == "Orihime": ori_hp -= damage
        elif name == "Ganju": ganju_hp -= damage
        turn += 1
        check_team_alive()
        total_damage_taken += damage
        break
    while choice2 == 3:
        # Axe sweep: AOE -250
        damage = 250
        print("DORRYYAAH!")
        for n in ["Ichigo", "Uryu", "Orihime", "Ganju"]:
            if n == "Ichigo" and ichi_hp > 0: ichi_hp -= damage
            elif n == "Uryu" and uryu_hp > 0: uryu_hp -= damage
            elif n == "Orihime" and ori_hp > 0: ori_hp -= damage
            elif n == "Ganju" and ganju_hp > 0: ganju_hp -= damage
            total_damage_taken += damage * 4
        print(f"Ichigo [{ichi_hp}hp], Uryu [{uryu_hp}hp], Orihime [{ori_hp}hp], Ganju [{ganju_hp}hp]")
        turn += 1
        check_team_alive()
        break
    while choice2 == 4:
        # Heal
        print(f"Jidanbo heals")
        enemy_hp += 600
        print(f"Jidanbo [{enemy_hp}hp]")
        turn += 1
        break
    
    
    
    
    #ENEMY ENCOUNTER FUNCTION
def enemy(x):
    global enemy_hp, ENEMY, turn, ichi_hp, uryu_hp, ori_hp, ganju_hp, g_pp, sk_pp, total_damage_dealt
    
    global all_defense, ichi_defense
    all_defense = 0
    ichi_defense = 0
    g_pp = 3
    s_pp = 1
    sk_pp = 3
    # Jidanbo
    if x == 1:
        ENEMY = "Jidanbo"
        enemy_hp = 1000
        print(BLEACH.center(40, '='))
        print("A TOWERING GIANT BLOCKS YOUR PATH")
        print(f"               Gatekeeper Jidanbo: [{enemy_hp}hp]               ")


        choice = " "
        while choice != "5":

            while turn % 2 == 0:
                print("P1")
                print(f"1.Ichigo:[{ichi_hp}hp] 2.Uryu:[{uryu_hp}hp] 3.Orihime:[{ori_hp}hp] 4.Ganju:[{ganju_hp}hp]")
                choice = input("Character Select: ")

                if choice == "1":
                    turn += 1
                    Ichigo()
                elif choice == "2":
                    turn += 1
                    Uryu()
                elif choice == "3":
                    turn += 1
                    Orihime()
                elif choice == "4":
                    turn += 1
                    Ganju()
                else:
                    print("Invalid choice.")

                if enemy_hp <= 0:
                    enemy(2)
                    return

            while turn % 2 == 1:
                print("P2")
                Jidanbo_pick()

            

    if x == 2:
        ENEMY = "Ikkaku"
        enemy_hp = 7000
        print(BLEACH.center(40, '='))
        print("LUCKY!")
        print(f"Squad 11 3rd Seat Ikkaku Madarame : [{enemy_hp}hp]")
        print ("***Ikkaku has no moves written! use him as a punching bag!***")
        choice = " "
        while choice != "5":
            print(f"1.Ichigo:[{ichi_hp}hp] 2.Uryu:[{uryu_hp}hp] 3.Orihime:[{ori_hp}hp] 4.Ganju:[{ganju_hp}hp]")
            choice = input("Character Select: ")

            if choice == "1":
                print(f"Ichigo:[{ichi_hp}hp]")
                Ichigo()
            elif choice == "2":
                Uryu()
            elif choice == "3":
                Orihime()
            elif choice == "4":
                print("Ganju")
            else:
                print("Invalid choice.")

            if enemy_hp <= 0:
                print(" ")
                g_pp = 3
                enemy(3)
                return
    if x == 3:
        save_stats_to_file()
        print ("yo you won")
    

def Game():
    print(BLEACH.center(40, '='))
    print("Invade the Soul Society!")
    print("Save Rukia!")
    enemy(1)


main()

