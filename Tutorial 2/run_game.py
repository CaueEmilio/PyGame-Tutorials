# nuitka-project: --standalone 
# nuitka-project: --windows-console-mode=disable 
# nuitka-project: --msvc=latest 
# nuitka-project: --include-data-dir=./font=Font 
# nuitka-project: --include-data-dir=./graphics=Graphics 
# nuitka-project: --windows-icon-from-ico=Alien.ico
# nuitka-project: --product-name="Rain Drop Game"
# nuitka-project: --product-version=1.0.0

import firstcompletegame

if __name__ == "__main__":
    firstcompletegame.run_game()

# run 
# nuitka run_game.py
# to create a standalone executable