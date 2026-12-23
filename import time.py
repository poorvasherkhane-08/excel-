import time
import sys
import os
import random
C1 = '\033[38;5;147m'
C2 = '\033[38;5;175m'
C3 = '\033[38;5;180m'
C4 = '\033[38;5;168m'
FAINT = '\033[38;5;250m'
BOLD = '\033[1m'
RESET = '\033[0m'

def aesthetic_typing(text, color, speed=0.065):
    for char in text:
        sys.stdout.write(f"{BOLD}{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(speed + random.uniform(-0.008, 0.012))

def run_aankhein_code():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"\n{FAINT}      ╭─────────────────────────╮{RESET}")
    print(f"{C3}      │   python × aankhein     │{RESET}")
    print(f"{FAINT}      ╰─────────────────────────╯{RESET}\n")
    time.sleep(1.1)

    lyrics = [
        ("Uski aankhon mein fayla kajal...", C1),
        ("baaton se karti ghayal...", C1),
        ("Saanson mein uska hi hai naam...", C2),
        ("meri neendein udi hai jab se...", C2),
        ("Tu aa gayi jeevan mein...", C3),
        ("roshan kar de tu mujhko aaj...", C4)
    ]

    for i, (line, color) in enumerate(lyrics):
        sys.stdout.write("     ")
        aesthetic_typing(line, color)
        
        if i % 2 == 0:
            sys.stdout.write("  ✦")
        else:
            sys.stdout.write("  ❀")
        print()
        time.sleep(1.4)

    print(f"\n{FAINT}      ─────────────────────────{RESET}")
    print(f"{C4}         coded with feelings ✨{RESET}\n")

if __name__ == "__main__":
    run_aankhein_code()