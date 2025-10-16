#!/usr/bin/env python3
"""
Witch's Poison Game Launcher

Choose between console version or GUI version of the game.
"""

import sys
import os

def main():
    print("🧙‍♀️ Witch's Poison Game")
    print("=" * 40)
    print("Choose your game version:")
    print("1. GUI Version (Graphical Interface)")
    print("2. Console Version (Text-based)")
    print("3. Exit")
    print()
    
    while True:
        try:
            choice = input("Enter your choice (1-3): ").strip()
            
            if choice == "1":
                print("\nStarting GUI version...")
                try:
                    from witch_poison_gui import main as gui_main
                    gui_main()
                except ImportError as e:
                    print(f"Error importing GUI version: {e}")
                    print("Make sure tkinter is installed.")
                except Exception as e:
                    print(f"Error running GUI version: {e}")
                break
                
            elif choice == "2":
                print("\nStarting console version...")
                try:
                    from witch_poison_game import main as console_main
                    console_main()
                except ImportError as e:
                    print(f"Error importing console version: {e}")
                except Exception as e:
                    print(f"Error running console version: {e}")
                break
                
            elif choice == "3":
                print("\n👋 Goodbye!")
                sys.exit(0)
                
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            sys.exit(0)
        except EOFError:
            print("\n\n👋 Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()