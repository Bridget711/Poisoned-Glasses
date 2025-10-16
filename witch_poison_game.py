#!/usr/bin/env python3
"""
Witch's Poison Game - Python Console Version

A strategic game where players secretly poison glasses and then take turns drinking.
The player who drinks poison loses the game.

Game Rules:
- Each player takes turns selecting a glass to poison (secretly)
- Other players cannot see the poisoning choices
- Then players take turns drinking from glasses
- The player who drinks poison loses the game
"""

import os
import sys
import json
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum


class GamePhase(Enum):
    SETUP = "setup"
    POISON = "poison"
    DRINK = "drink"
    RESULT = "result"


@dataclass
class GameConfig:
    glass_count: int
    player_count: int


@dataclass
class PoisonedGlass:
    glass_index: int
    poisoned_by: List[int]


@dataclass
class GameState:
    phase: GamePhase
    config: GameConfig
    current_player: int
    poisoned_glasses: List[PoisonedGlass]
    drunk_glasses: List[int]
    dead_player: Optional[int]
    killer_glass: Optional[PoisonedGlass]


class WitchPoisonGame:
    """Main game class that handles all game logic and user interaction."""
    
    SAVE_FILE = "witch_poison_config.json"
    
    def __init__(self):
        self.game_state = self._initialize_game_state()
    
    def _initialize_game_state(self) -> GameState:
        """Initialize game state with default or saved configuration."""
        config = self._load_config()
        return GameState(
            phase=GamePhase.SETUP,
            config=config,
            current_player=1,
            poisoned_glasses=[],
            drunk_glasses=[],
            dead_player=None,
            killer_glass=None
        )
    
    def _load_config(self) -> GameConfig:
        """Load game configuration from file or use defaults."""
        try:
            if os.path.exists(self.SAVE_FILE):
                with open(self.SAVE_FILE, 'r') as f:
                    data = json.load(f)
                    return GameConfig(
                        glass_count=data.get('glass_count', 6),
                        player_count=data.get('player_count', 2)
                    )
        except (json.JSONDecodeError, KeyError):
            pass
        
        return GameConfig(glass_count=6, player_count=2)
    
    def _save_config(self, config: GameConfig):
        """Save game configuration to file."""
        try:
            with open(self.SAVE_FILE, 'w') as f:
                json.dump(asdict(config), f)
        except IOError:
            pass  # Silently fail if we can't save
    
    def clear_screen(self):
        """Clear the console screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title: str):
        """Print a formatted header."""
        print("=" * 60)
        print(f"🧙‍♀️ {title.center(54)} 🧙‍♀️")
        print("=" * 60)
        print()
    
    def print_glasses(self, show_poison: bool = False, highlight_drunk: bool = True):
        """Print visual representation of glasses."""
        config = self.game_state.config
        glasses_per_row = min(10, config.glass_count)
        
        print("Glasses:")
        print()
        
        for row_start in range(0, config.glass_count, glasses_per_row):
            row_end = min(row_start + glasses_per_row, config.glass_count)
            
            # Glass numbers
            numbers = []
            for i in range(row_start, row_end):
                numbers.append(f"{i+1:2d}")
            print("   " + "  ".join(numbers))
            
            # Glass representations
            glasses = []
            for i in range(row_start, row_end):
                is_poisoned = any(pg.glass_index == i for pg in self.game_state.poisoned_glasses)
                is_drunk = i in self.game_state.drunk_glasses
                
                if is_drunk and highlight_drunk:
                    glass_char = "❌"  # Drunk glass
                elif is_poisoned and show_poison:
                    glass_char = "🧪"  # Poisoned glass
                else:
                    glass_char = "🍷"  # Normal glass
                
                glasses.append(f" {glass_char}")
            
            print("   " + "  ".join(glasses))
            print()
    
    def get_valid_input(self, prompt: str, valid_range: Tuple[int, int]) -> int:
        """Get valid integer input from user within specified range."""
        min_val, max_val = valid_range
        
        while True:
            try:
                value = input(f"{prompt} ({min_val}-{max_val}): ").strip()
                if not value:
                    continue
                
                num = int(value)
                if min_val <= num <= max_val:
                    return num
                else:
                    print(f"❌ Please enter a number between {min_val} and {max_val}")
            except ValueError:
                print("❌ Please enter a valid number")
            except KeyboardInterrupt:
                print("\n\n👋 Game interrupted. Goodbye!")
                sys.exit(0)
    
    def setup_phase(self):
        """Handle game setup phase."""
        self.clear_screen()
        self.print_header("WITCH'S POISON - GAME SETUP")
        
        print("🎮 Welcome to Witch's Poison!")
        print()
        print("Game Rules:")
        print("• Each player takes turns selecting a glass to poison")
        print("• Other players cannot see the poisoning choices")
        print("• Then players take turns drinking from glasses")
        print("• The player who drinks poison loses the game")
        print()
        
        # Get glass count
        print("Configure Game Settings:")
        print()
        glass_count = self.get_valid_input("Number of glasses", (3, 20))
        
        # Get player count
        max_players = min(6, glass_count - 1)
        player_count = self.get_valid_input("Number of players", (2, max_players))
        
        # Validate configuration
        if player_count >= glass_count:
            print("❌ Number of players must be less than number of glasses!")
            input("Press Enter to try again...")
            return self.setup_phase()
        
        # Save and start game
        config = GameConfig(glass_count=glass_count, player_count=player_count)
        self._save_config(config)
        self.start_game(config)
    
    def start_game(self, config: GameConfig):
        """Start a new game with given configuration."""
        self.game_state = GameState(
            phase=GamePhase.POISON,
            config=config,
            current_player=1,
            poisoned_glasses=[],
            drunk_glasses=[],
            dead_player=None,
            killer_glass=None
        )
        self.poison_phase()
    
    def poison_phase(self):
        """Handle poison phase where players secretly select glasses to poison."""
        while self.game_state.current_player <= self.game_state.config.player_count:
            self.clear_screen()
            self.print_header("POISON PHASE")
            
            current_player = self.game_state.current_player
            total_poison_count = sum(len(pg.poisoned_by) for pg in self.game_state.poisoned_glasses)
            
            print(f"Current Player: Player {current_player}")
            print(f"Poisoned: {total_poison_count}/{self.game_state.config.player_count}")
            print()
            print("⚠️  OTHER PLAYERS SHOULD LOOK AWAY FROM THE SCREEN!")
            print()
            
            self.print_glasses(show_poison=False, highlight_drunk=False)
            
            print(f"Player {current_player}, please select a glass to poison:")
            
            # Get glass selection
            glass_choice = self.get_valid_input("Glass number", (1, self.game_state.config.glass_count))
            glass_index = glass_choice - 1
            
            # Confirm selection
            print()
            print(f"You selected glass #{glass_choice}")
            confirm = input("Are you sure you want to poison this glass? (y/n): ").strip().lower()
            
            if confirm in ['y', 'yes']:
                self.poison_glass(glass_index)
            else:
                continue  # Ask again
    
    def poison_glass(self, glass_index: int):
        """Add poison to a glass."""
        current_player = self.game_state.current_player
        
        # Find existing poison record or create new one
        existing_poison = None
        for pg in self.game_state.poisoned_glasses:
            if pg.glass_index == glass_index:
                existing_poison = pg
                break
        
        if existing_poison:
            existing_poison.poisoned_by.append(current_player)
        else:
            new_poison = PoisonedGlass(
                glass_index=glass_index,
                poisoned_by=[current_player]
            )
            self.game_state.poisoned_glasses.append(new_poison)
        
        # Move to next player or next phase
        self.game_state.current_player += 1
        
        if self.game_state.current_player > self.game_state.config.player_count:
            self.game_state.phase = GamePhase.DRINK
            self.game_state.current_player = 1
            self.drink_phase()
    
    def drink_phase(self):
        """Handle drink phase where players take turns drinking from glasses."""
        while True:
            self.clear_screen()
            self.print_header("DRINK PHASE")
            
            current_player = self.game_state.current_player
            
            print(f"Current Player: Player {current_player}")
            print(f"Glasses drunk: {len(self.game_state.drunk_glasses)}")
            print()
            
            self.print_glasses(show_poison=False, highlight_drunk=True)
            
            # Get available glasses
            available_glasses = []
            for i in range(self.game_state.config.glass_count):
                if i not in self.game_state.drunk_glasses:
                    available_glasses.append(i + 1)
            
            if not available_glasses:
                print("🎉 All glasses have been drunk! Game ends in a draw!")
                input("Press Enter to continue...")
                self.show_results()
                return
            
            print(f"Available glasses: {', '.join(map(str, available_glasses))}")
            print()
            print(f"Player {current_player}, select a glass to drink:")
            
            # Get glass selection
            while True:
                glass_choice = self.get_valid_input("Glass number", (1, self.game_state.config.glass_count))
                glass_index = glass_choice - 1
                
                if glass_index in self.game_state.drunk_glasses:
                    print("❌ That glass has already been drunk! Choose another.")
                    continue
                
                break
            
            # Confirm selection
            print()
            print(f"You selected glass #{glass_choice}")
            confirm = input("Are you sure you want to drink from this glass? (y/n): ").strip().lower()
            
            if confirm in ['y', 'yes']:
                self.drink_glass(glass_index)
            else:
                continue  # Ask again
    
    def drink_glass(self, glass_index: int):
        """Player drinks from a glass."""
        current_player = self.game_state.current_player
        
        # Add to drunk glasses
        self.game_state.drunk_glasses.append(glass_index)
        
        # Check if glass is poisoned
        poisoned_glass = None
        for pg in self.game_state.poisoned_glasses:
            if pg.glass_index == glass_index:
                poisoned_glass = pg
                break
        
        if poisoned_glass:
            # Player dies, game ends
            self.game_state.phase = GamePhase.RESULT
            self.game_state.dead_player = current_player
            self.game_state.killer_glass = poisoned_glass
            self.show_results()
        else:
            # Continue to next player
            self.game_state.current_player += 1
            if self.game_state.current_player > self.game_state.config.player_count:
                self.game_state.current_player = 1
            
            # Brief pause to show result
            print()
            print(f"✅ Player {current_player} drinks safely!")
            input("Press Enter to continue...")
    
    def show_results(self):
        """Show game results."""
        self.clear_screen()
        self.print_header("GAME RESULTS")
        
        if self.game_state.dead_player:
            dead_player = self.game_state.dead_player
            killer_glass = self.game_state.killer_glass
            
            print(f"💀 Player {dead_player} has died from poison!")
            print()
            print(f"🧪 Glass #{killer_glass.glass_index + 1} was poisoned by:")
            for poisoner in killer_glass.poisoned_by:
                print(f"   • Player {poisoner}")
            
            print()
            print("🏆 Surviving players:")
            for i in range(1, self.game_state.config.player_count + 1):
                if i != dead_player:
                    print(f"   • Player {i}")
        else:
            print("🤝 Game ended in a draw - all glasses were drunk safely!")
        
        print()
        print("Final glass status:")
        self.print_glasses(show_poison=True, highlight_drunk=True)
        
        print()
        print("Legend:")
        print("🍷 - Normal glass")
        print("🧪 - Poisoned glass")
        print("❌ - Drunk glass")
        
        print()
        choice = input("Play again? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            self.reset_game()
        else:
            print("\n👋 Thanks for playing Witch's Poison!")
            sys.exit(0)
    
    def reset_game(self):
        """Reset game to setup phase."""
        self.game_state = self._initialize_game_state()
        self.setup_phase()
    
    def run(self):
        """Main game loop."""
        try:
            if self.game_state.phase == GamePhase.SETUP:
                self.setup_phase()
            elif self.game_state.phase == GamePhase.POISON:
                self.poison_phase()
            elif self.game_state.phase == GamePhase.DRINK:
                self.drink_phase()
            elif self.game_state.phase == GamePhase.RESULT:
                self.show_results()
        except KeyboardInterrupt:
            print("\n\n👋 Game interrupted. Goodbye!")
            sys.exit(0)


def main():
    """Main entry point."""
    print("🧙‍♀️ Welcome to Witch's Poison!")
    print("Loading game...")
    
    game = WitchPoisonGame()
    game.run()


if __name__ == "__main__":
    main()