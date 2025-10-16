#!/usr/bin/env python3
"""
Witch's Poison Game - Python GUI Version

A strategic game where players secretly poison glasses and then take turns drinking.
The player who drinks poison loses the game.

This version includes a complete graphical user interface using tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum
import math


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


class WineGlassWidget:
    """Widget representing a wine glass in the game."""
    
    def __init__(self, canvas, x, y, size, index, callback=None):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.size = size
        self.index = index
        self.callback = callback
        self.is_clickable = True
        self.is_poisoned = False
        self.is_drunk = False
        self.show_poison = False
        self.poisoned_by = []
        
        # Create glass visual elements
        self.glass_id = None
        self.number_id = None
        self.poison_id = None
        self.drunk_id = None
        
        self.draw()
    
    def draw(self):
        """Draw the wine glass on the canvas."""
        # Clear existing elements
        if self.glass_id:
            self.canvas.delete(self.glass_id)
        if self.number_id:
            self.canvas.delete(self.number_id)
        if self.poison_id:
            self.canvas.delete(self.poison_id)
        if self.drunk_id:
            self.canvas.delete(self.drunk_id)
        
        # Determine colors and state
        if self.is_drunk:
            fill_color = "#8B0000"  # Dark red for drunk glasses
            outline_color = "#FF0000"
        elif self.is_poisoned and self.show_poison:
            fill_color = "#4B0082"  # Indigo for poisoned glasses
            outline_color = "#8A2BE2"
        else:
            fill_color = "#8B4513" if self.is_clickable else "#D3D3D3"  # Brown or gray
            outline_color = "#654321" if self.is_clickable else "#A9A9A9"
        
        # Draw glass shape (trapezoid)
        points = [
            self.x - self.size//3, self.y + self.size//2,  # Bottom left
            self.x + self.size//3, self.y + self.size//2,  # Bottom right
            self.x + self.size//4, self.y - self.size//2,  # Top right
            self.x - self.size//4, self.y - self.size//2   # Top left
        ]
        
        self.glass_id = self.canvas.create_polygon(
            points,
            fill=fill_color,
            outline=outline_color,
            width=2,
            tags=f"glass_{self.index}"
        )
        
        # Draw glass number
        self.number_id = self.canvas.create_text(
            self.x, self.y - self.size//2 - 15,
            text=str(self.index + 1),
            font=("Arial", 10, "bold"),
            fill="black"
        )
        
        # Draw poison indicator if needed
        if self.is_poisoned and self.show_poison:
            self.poison_id = self.canvas.create_text(
                self.x, self.y,
                text="☠",
                font=("Arial", 16),
                fill="purple"
            )
        
        # Draw drunk indicator if needed
        if self.is_drunk:
            self.drunk_id = self.canvas.create_text(
                self.x, self.y + self.size//2 + 15,
                text="❌",
                font=("Arial", 12),
                fill="red"
            )
        
        # Bind click event
        if self.is_clickable and self.callback:
            self.canvas.tag_bind(f"glass_{self.index}", "<Button-1>", 
                               lambda e: self.callback(self.index))
            self.canvas.tag_bind(f"glass_{self.index}", "<Enter>", self.on_hover_enter)
            self.canvas.tag_bind(f"glass_{self.index}", "<Leave>", self.on_hover_leave)
    
    def on_hover_enter(self, event):
        """Handle mouse hover enter."""
        if self.is_clickable:
            self.canvas.config(cursor="hand2")
    
    def on_hover_leave(self, event):
        """Handle mouse hover leave."""
        self.canvas.config(cursor="")
    
    def update_state(self, is_clickable=None, is_poisoned=None, is_drunk=None, 
                    show_poison=None, poisoned_by=None):
        """Update the glass state and redraw."""
        if is_clickable is not None:
            self.is_clickable = is_clickable
        if is_poisoned is not None:
            self.is_poisoned = is_poisoned
        if is_drunk is not None:
            self.is_drunk = is_drunk
        if show_poison is not None:
            self.show_poison = show_poison
        if poisoned_by is not None:
            self.poisoned_by = poisoned_by
        
        self.draw()


class WitchPoisonGUI:
    """Main GUI application for Witch's Poison game."""
    
    SAVE_FILE = "witch_poison_config.json"
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧙‍♀️ Witch's Poison Game")
        self.root.geometry("1000x700")
        self.root.configure(bg="#2D1B69")  # Dark purple background
        
        # Game state
        self.game_state = self._initialize_game_state()
        self.glasses = []  # List of WineGlassWidget objects
        
        # GUI elements
        self.main_frame = None
        self.canvas = None
        self.info_frame = None
        self.button_frame = None
        
        # Initialize GUI
        self.setup_gui()
        self.show_setup_phase()
    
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
            pass
    
    def setup_gui(self):
        """Setup the main GUI layout."""
        # Main frame
        self.main_frame = tk.Frame(self.root, bg="#2D1B69")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            self.main_frame,
            text="🧙‍♀️ Witch's Poison Game",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#2D1B69"
        )
        title_label.pack(pady=(0, 20))
        
        # Info frame for game status
        self.info_frame = tk.Frame(self.main_frame, bg="#2D1B69")
        self.info_frame.pack(pady=(0, 20))
        
        # Canvas for glasses
        self.canvas = tk.Canvas(
            self.main_frame,
            width=800,
            height=400,
            bg="#4A3C8C",
            highlightthickness=2,
            highlightbackground="white"
        )
        self.canvas.pack(pady=(0, 20))
        
        # Button frame
        self.button_frame = tk.Frame(self.main_frame, bg="#2D1B69")
        self.button_frame.pack()
    
    def clear_info_frame(self):
        """Clear all widgets from info frame."""
        for widget in self.info_frame.winfo_children():
            widget.destroy()
    
    def clear_button_frame(self):
        """Clear all widgets from button frame."""
        for widget in self.button_frame.winfo_children():
            widget.destroy()
    
    def clear_canvas(self):
        """Clear the canvas and glasses list."""
        self.canvas.delete("all")
        self.glasses.clear()
    
    def show_setup_phase(self):
        """Display the game setup interface."""
        self.clear_info_frame()
        self.clear_button_frame()
        self.clear_canvas()
        
        # Setup info
        setup_label = tk.Label(
            self.info_frame,
            text="Game Setup - Configure Settings",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#2D1B69"
        )
        setup_label.pack()
        
        # Configuration frame
        config_frame = tk.Frame(self.info_frame, bg="#2D1B69")
        config_frame.pack(pady=20)
        
        # Glass count
        glass_frame = tk.Frame(config_frame, bg="#2D1B69")
        glass_frame.pack(pady=10)
        
        tk.Label(
            glass_frame,
            text="Number of Glasses (3-20):",
            font=("Arial", 12),
            fg="white",
            bg="#2D1B69"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.glass_var = tk.IntVar(value=self.game_state.config.glass_count)
        glass_spinbox = tk.Spinbox(
            glass_frame,
            from_=3,
            to=20,
            textvariable=self.glass_var,
            width=10,
            font=("Arial", 12)
        )
        glass_spinbox.pack(side=tk.LEFT)
        
        # Player count
        player_frame = tk.Frame(config_frame, bg="#2D1B69")
        player_frame.pack(pady=10)
        
        tk.Label(
            player_frame,
            text="Number of Players (2-6):",
            font=("Arial", 12),
            fg="white",
            bg="#2D1B69"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.player_var = tk.IntVar(value=self.game_state.config.player_count)
        player_spinbox = tk.Spinbox(
            player_frame,
            from_=2,
            to=6,
            textvariable=self.player_var,
            width=10,
            font=("Arial", 12)
        )
        player_spinbox.pack(side=tk.LEFT)
        
        # Game rules
        rules_frame = tk.Frame(self.info_frame, bg="#4A3C8C", relief=tk.RAISED, bd=2)
        rules_frame.pack(pady=20, padx=20, fill=tk.X)
        
        tk.Label(
            rules_frame,
            text="Game Rules:",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#4A3C8C"
        ).pack(pady=(10, 5))
        
        rules = [
            "• Each player takes turns selecting a glass to poison",
            "• Other players cannot see the poisoning choices",
            "• Then players take turns drinking from glasses",
            "• The player who drinks poison loses the game"
        ]
        
        for rule in rules:
            tk.Label(
                rules_frame,
                text=rule,
                font=("Arial", 10),
                fg="white",
                bg="#4A3C8C",
                anchor=tk.W
            ).pack(anchor=tk.W, padx=20, pady=2)
        
        tk.Label(rules_frame, text="", bg="#4A3C8C").pack(pady=5)  # Spacer
        
        # Start button
        start_button = tk.Button(
            self.button_frame,
            text="Start Game 🎮",
            font=("Arial", 16, "bold"),
            bg="#28A745",
            fg="white",
            padx=30,
            pady=10,
            command=self.start_game
        )
        start_button.pack()
    
    def start_game(self):
        """Start a new game with current configuration."""
        glass_count = self.glass_var.get()
        player_count = self.player_var.get()
        
        # Validate configuration
        if glass_count < 3 or glass_count > 20:
            messagebox.showerror("Invalid Configuration", 
                               "Number of glasses must be between 3 and 20!")
            return
        
        if player_count < 2 or player_count > 6:
            messagebox.showerror("Invalid Configuration", 
                               "Number of players must be between 2 and 6!")
            return
        
        if player_count >= glass_count:
            messagebox.showerror("Invalid Configuration", 
                               "Number of players must be less than number of glasses!")
            return
        
        # Save configuration and start game
        config = GameConfig(glass_count=glass_count, player_count=player_count)
        self._save_config(config)
        
        self.game_state = GameState(
            phase=GamePhase.POISON,
            config=config,
            current_player=1,
            poisoned_glasses=[],
            drunk_glasses=[],
            dead_player=None,
            killer_glass=None
        )
        
        self.show_poison_phase()
    
    def calculate_glass_layout(self, glass_count):
        """Calculate optimal layout for glasses."""
        canvas_width = 800
        canvas_height = 400
        glass_size = 40
        
        # Calculate grid dimensions
        cols = min(10, glass_count)
        if glass_count <= 4:
            cols = 2
        elif glass_count <= 9:
            cols = 3
        elif glass_count <= 16:
            cols = 4
        elif glass_count <= 25:
            cols = 5
        else:
            cols = min(8, int(math.sqrt(glass_count)) + 1)
        
        rows = math.ceil(glass_count / cols)
        
        # Calculate spacing
        total_width = cols * glass_size + (cols - 1) * 20
        total_height = rows * glass_size + (rows - 1) * 30
        
        start_x = (canvas_width - total_width) // 2 + glass_size // 2
        start_y = (canvas_height - total_height) // 2 + glass_size // 2
        
        positions = []
        for i in range(glass_count):
            row = i // cols
            col = i % cols
            x = start_x + col * (glass_size + 20)
            y = start_y + row * (glass_size + 30)
            positions.append((x, y))
        
        return positions
    
    def create_glasses(self, callback=None):
        """Create wine glass widgets on the canvas."""
        self.clear_canvas()
        
        positions = self.calculate_glass_layout(self.game_state.config.glass_count)
        
        for i in range(self.game_state.config.glass_count):
            x, y = positions[i]
            glass = WineGlassWidget(
                self.canvas, x, y, 40, i, callback
            )
            self.glasses.append(glass)
    
    def show_poison_phase(self):
        """Display the poison phase interface."""
        self.clear_info_frame()
        self.clear_button_frame()
        
        # Phase info
        phase_label = tk.Label(
            self.info_frame,
            text="🧪 Poison Phase",
            font=("Arial", 20, "bold"),
            fg="#90EE90",
            bg="#2D1B69"
        )
        phase_label.pack()
        
        # Current player info
        current_player_label = tk.Label(
            self.info_frame,
            text=f"Current Player: Player {self.game_state.current_player}",
            font=("Arial", 14),
            fg="white",
            bg="#2D1B69"
        )
        current_player_label.pack(pady=5)
        
        # Poison count
        total_poison_count = sum(len(pg.poisoned_by) for pg in self.game_state.poisoned_glasses)
        poison_count_label = tk.Label(
            self.info_frame,
            text=f"Poisoned: {total_poison_count}/{self.game_state.config.player_count}",
            font=("Arial", 12),
            fg="yellow",
            bg="#2D1B69"
        )
        poison_count_label.pack()
        
        # Warning
        warning_label = tk.Label(
            self.info_frame,
            text="⚠️ OTHER PLAYERS SHOULD LOOK AWAY FROM THE SCREEN!",
            font=("Arial", 12, "bold"),
            fg="red",
            bg="#2D1B69"
        )
        warning_label.pack(pady=10)
        
        # Instructions
        instruction_label = tk.Label(
            self.info_frame,
            text=f"Player {self.game_state.current_player}, please select a glass to poison",
            font=("Arial", 12),
            fg="white",
            bg="#2D1B69"
        )
        instruction_label.pack(pady=5)
        
        # Create glasses
        self.create_glasses(callback=self.on_glass_click_poison)
        
        # Update glass states
        for glass in self.glasses:
            glass.update_state(
                is_clickable=True,
                is_poisoned=False,
                show_poison=False
            )
    
    def on_glass_click_poison(self, glass_index):
        """Handle glass click during poison phase."""
        result = messagebox.askyesno(
            "Confirm Poison",
            f"Player {self.game_state.current_player}, you selected glass #{glass_index + 1}.\n\n"
            f"Are you sure you want to poison this glass?"
        )
        
        if result:
            self.poison_glass(glass_index)
    
    def poison_glass(self, glass_index):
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
            self.show_drink_phase()
        else:
            self.show_poison_phase()
    
    def show_drink_phase(self):
        """Display the drink phase interface."""
        self.clear_info_frame()
        self.clear_button_frame()
        
        # Phase info
        phase_label = tk.Label(
            self.info_frame,
            text="🍷 Drink Phase",
            font=("Arial", 20, "bold"),
            fg="#FFA500",
            bg="#2D1B69"
        )
        phase_label.pack()
        
        # Current player info
        current_player_label = tk.Label(
            self.info_frame,
            text=f"Current Player: Player {self.game_state.current_player}",
            font=("Arial", 14),
            fg="white",
            bg="#2D1B69"
        )
        current_player_label.pack(pady=5)
        
        # Drunk count
        drunk_count_label = tk.Label(
            self.info_frame,
            text=f"Glasses drunk: {len(self.game_state.drunk_glasses)}/{self.game_state.config.glass_count}",
            font=("Arial", 12),
            fg="yellow",
            bg="#2D1B69"
        )
        drunk_count_label.pack()
        
        # Instructions
        instruction_label = tk.Label(
            self.info_frame,
            text=f"Player {self.game_state.current_player}, please select a glass to drink. Beware of poison!",
            font=("Arial", 12),
            fg="white",
            bg="#2D1B69"
        )
        instruction_label.pack(pady=10)
        
        # Create glasses
        self.create_glasses(callback=self.on_glass_click_drink)
        
        # Update glass states
        for i, glass in enumerate(self.glasses):
            is_available = i not in self.game_state.drunk_glasses
            is_drunk = i in self.game_state.drunk_glasses
            poisoned_glass = next((pg for pg in self.game_state.poisoned_glasses if pg.glass_index == i), None)
            is_poisoned = poisoned_glass is not None
            
            glass.update_state(
                is_clickable=is_available,
                is_poisoned=is_poisoned,
                is_drunk=is_drunk,
                show_poison=is_drunk,
                poisoned_by=poisoned_glass.poisoned_by if poisoned_glass else []
            )
    
    def on_glass_click_drink(self, glass_index):
        """Handle glass click during drink phase."""
        if glass_index in self.game_state.drunk_glasses:
            messagebox.showwarning("Invalid Selection", 
                                 "That glass has already been drunk! Choose another.")
            return
        
        result = messagebox.askyesno(
            "Confirm Drink",
            f"Player {self.game_state.current_player}, you selected glass #{glass_index + 1}.\n\n"
            f"Are you sure you want to drink from this glass?"
        )
        
        if result:
            self.drink_glass(glass_index)
    
    def drink_glass(self, glass_index):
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
            self.show_result_phase()
        else:
            # Continue to next player
            self.game_state.current_player += 1
            if self.game_state.current_player > self.game_state.config.player_count:
                self.game_state.current_player = 1
            
            # Show safe drink message
            messagebox.showinfo("Safe!", f"Player {current_player} drinks safely! ✅")
            
            # Check if all glasses are drunk (draw condition)
            if len(self.game_state.drunk_glasses) == self.game_state.config.glass_count:
                messagebox.showinfo("Draw!", "All glasses have been drunk! Game ends in a draw! 🤝")
                self.show_result_phase()
            else:
                self.show_drink_phase()
    
    def show_result_phase(self):
        """Display the game results."""
        self.clear_info_frame()
        self.clear_button_frame()
        
        # Phase info
        phase_label = tk.Label(
            self.info_frame,
            text="💀 Game Over",
            font=("Arial", 24, "bold"),
            fg="red",
            bg="#2D1B69"
        )
        phase_label.pack(pady=(0, 10))
        
        if self.game_state.dead_player:
            # Death result
            death_label = tk.Label(
                self.info_frame,
                text=f"Player {self.game_state.dead_player} Died from Poison!",
                font=("Arial", 16, "bold"),
                fg="red",
                bg="#2D1B69"
            )
            death_label.pack(pady=5)
            
            # Killer glass info
            if self.game_state.killer_glass:
                killer_info = tk.Label(
                    self.info_frame,
                    text=f"Fatal Poison: Glass #{self.game_state.killer_glass.glass_index + 1}",
                    font=("Arial", 14),
                    fg="white",
                    bg="#2D1B69"
                )
                killer_info.pack(pady=2)
                
                poison_count = len(self.game_state.killer_glass.poisoned_by)
                if poison_count > 1:
                    poisoner_info = tk.Label(
                        self.info_frame,
                        text=f"Contains {poison_count} poisons! Poisoned by: Player {', '.join(map(str, self.game_state.killer_glass.poisoned_by))}",
                        font=("Arial", 12),
                        fg="yellow",
                        bg="#2D1B69"
                    )
                    poisoner_info.pack(pady=2)
                    
                    multiple_poison_label = tk.Label(
                        self.info_frame,
                        text=f"💀 Multiple poisons! This glass was poisoned {poison_count} times!",
                        font=("Arial", 10),
                        fg="red",
                        bg="#2D1B69"
                    )
                    multiple_poison_label.pack(pady=2)
                else:
                    poisoner_info = tk.Label(
                        self.info_frame,
                        text=f"Poisoned by: Player {self.game_state.killer_glass.poisoned_by[0]}",
                        font=("Arial", 12),
                        fg="yellow",
                        bg="#2D1B69"
                    )
                    poisoner_info.pack(pady=2)
            
            # Survivors
            survivors = [i for i in range(1, self.game_state.config.player_count + 1) 
                        if i != self.game_state.dead_player]
            if survivors:
                survivor_label = tk.Label(
                    self.info_frame,
                    text=f"🏆 Surviving players: {', '.join(f'Player {s}' for s in survivors)}",
                    font=("Arial", 12),
                    fg="green",
                    bg="#2D1B69"
                )
                survivor_label.pack(pady=5)
        else:
            # Draw result
            draw_label = tk.Label(
                self.info_frame,
                text="🤝 Game ended in a draw - all glasses were drunk safely!",
                font=("Arial", 14),
                fg="green",
                bg="#2D1B69"
            )
            draw_label.pack(pady=10)
        
        # Create glasses with final state
        self.create_glasses()
        
        # Update all glasses to show final state
        for i, glass in enumerate(self.glasses):
            poisoned_glass = next((pg for pg in self.game_state.poisoned_glasses if pg.glass_index == i), None)
            is_poisoned = poisoned_glass is not None
            is_drunk = i in self.game_state.drunk_glasses
            
            glass.update_state(
                is_clickable=False,
                is_poisoned=is_poisoned,
                is_drunk=is_drunk,
                show_poison=True,
                poisoned_by=poisoned_glass.poisoned_by if poisoned_glass else []
            )
        
        # Statistics
        stats_frame = tk.Frame(self.info_frame, bg="#4A3C8C", relief=tk.RAISED, bd=2)
        stats_frame.pack(pady=20, padx=20, fill=tk.X)
        
        tk.Label(
            stats_frame,
            text="Game Statistics:",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#4A3C8C"
        ).pack(pady=(10, 5))
        
        stats_text = f"• Total glasses: {self.game_state.config.glass_count}\n"
        stats_text += f"• Number of players: {self.game_state.config.player_count}\n"
        stats_text += f"• Poisoned glasses: {len(self.game_state.poisoned_glasses)}\n"
        stats_text += f"• Glasses drunk: {len(self.game_state.drunk_glasses)}"
        
        tk.Label(
            stats_frame,
            text=stats_text,
            font=("Arial", 10),
            fg="white",
            bg="#4A3C8C",
            justify=tk.LEFT
        ).pack(padx=20, pady=(0, 10))
        
        # Multiple poison warning
        if any(len(glass.poisoned_by) > 1 for glass in self.game_state.poisoned_glasses):
            warning_label = tk.Label(
                stats_frame,
                text="⚠️ This game had multiple poisons in the same glass!",
                font=("Arial", 10, "bold"),
                fg="red",
                bg="#4A3C8C"
            )
            warning_label.pack(pady=(0, 10))
        
        # Play again button
        play_again_button = tk.Button(
            self.button_frame,
            text="Play Again 🎮",
            font=("Arial", 16, "bold"),
            bg="#007BFF",
            fg="white",
            padx=30,
            pady=10,
            command=self.reset_game
        )
        play_again_button.pack()
    
    def reset_game(self):
        """Reset game to setup phase."""
        self.game_state = self._initialize_game_state()
        self.show_setup_phase()
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()


def main():
    """Main entry point."""
    app = WitchPoisonGUI()
    app.run()


if __name__ == "__main__":
    main()