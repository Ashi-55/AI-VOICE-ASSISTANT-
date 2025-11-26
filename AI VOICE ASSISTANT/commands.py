import os
import webbrowser
import logging
from typing import Dict, Callable, Any, Optional
from config import Config, logger

class CommandHandler:
    """Handles execution of various commands."""
    
    def __init__(self):
        self.commands: Dict[str, Callable[[str], str]] = {
            "open": self._handle_open_command,
            "search": self._handle_search_command,
            "clear": self._handle_clear_command,
            "exit": self._handle_exit_command,
            "help": self._handle_help_command,
        }
        
        # Common applications and their default paths (Windows)
        self.applications = {
            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "explorer": "explorer.exe",
        }
        
        # Common websites
        self.websites = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://www.github.com",
        }
    
    def execute_command(self, command: str, *args: str) -> str:
        """Execute a command with the given arguments."""
        command = command.lower()
        if command in self.commands:
            try:
                return self.commands[command](' '.join(args) if args else '')
            except Exception as e:
                logger.error(f"Error executing command '{command}': {e}")
                return f"Sorry, I encountered an error: {str(e)}"
        return ""
    
    def _handle_open_command(self, args: str) -> str:
        """Handle the 'open' command."""
        if not args:
            return "Please specify what you'd like to open."
        
        target = args.lower()
        
        # Try to open an application
        if target in self.applications:
            try:
                os.startfile(self.applications[target])
                return f"Opening {target}..."
            except Exception as e:
                return f"Couldn't open {target}. Error: {str(e)}"
        
        # Try to open a website
        if target in self.websites:
            webbrowser.open(self.websites[target])
            return f"Opening {target} in your browser..."
        
        # If not found in predefined lists, try to open as a URL
        if target.startswith(('http://', 'https://', 'www.')):
            webbrowser.open(target if target.startswith('http') else f'https://{target}')
            return f"Opening {target}..."
        
        return f"I don't know how to open '{args}'. Type 'help' for available commands."
    
    def _handle_search_command(self, query: str) -> str:
        """Handle the 'search' command."
        if not query:
            return "Please specify what you'd like to search for."
        
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        return f"Searching the web for {query}..."
    
    def _handle_clear_command(self, _: str = '') -> str:
        """Handle the 'clear' command."""
        os.system('cls' if os.name == 'nt' else 'clear')
        return ""
    
    def _handle_exit_command(self, _: str = '') -> str:
        """Handle the 'exit' command."""
        return "exit"
    
    def _handle_help_command(self, _: str = '') -> str:
        """Handle the 'help' command."""
        help_text = """
        Here's what I can do for you:
        - Open applications: 'open chrome', 'open notepad', etc.
        - Open websites: 'open google', 'open youtube', etc.
        - Search the web: 'search for artificial intelligence'
        - Clear screen: 'clear'
        - Exit: 'exit' or 'goodbye'
        - Get help: 'help'
        
        You can also chat with me naturally for other tasks!
        """
        return help_text
