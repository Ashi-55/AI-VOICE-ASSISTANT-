import sys
import signal
from colorama import init, Fore
from config import Config, logger
from speech import SpeechEngine
from llm_client import LLMClient
from commands import CommandHandler

class VoiceAssistant:
    """Main Voice Assistant application class."""
    
    def __init__(self):
        """Initialize the voice assistant with all necessary components."""
        # Initialize colorama for colored console output
        init(autoreset=True)
        
        # Set up signal handler for graceful exit
        signal.signal(signal.SIGINT, self._signal_handler)
        
        # Initialize components
        self.speech_engine = SpeechEngine()
        self.llm_client = LLMClient()
        self.command_handler = CommandHandler()
        
        # Greeting message
        self.greeting = "Jarvis at your service. How can I help you today?"
        self.exit_phrases = ["exit", "goodbye", "bye", "quit", "shut down"]
        
        logger.info("Voice Assistant initialized")
    
    def _signal_handler(self, signum, frame):
        """Handle interrupt signals for graceful shutdown."""
        print("\nShutting down...")
        self._cleanup()
        sys.exit(0)
    
    def _cleanup(self):
        """Clean up resources before exiting."""
        logger.info("Cleaning up resources...")
        del self.speech_engine
    
    def _process_input(self, user_input: str) -> str:
        """Process user input and return a response."""
        # Check for empty input
        if not user_input.strip():
            return "I didn't catch that. Could you please repeat?"
        
        # Check for exit commands
        if any(phrase in user_input.lower() for phrase in self.exit_phrases):
            return "exit"
        
        # Check for commands (first word matches a command)
        first_word = user_input.split(' ', 1)[0].lower()
        if first_word in self.command_handler.commands:
            args = user_input.split(' ', 1)[1] if ' ' in user_input else ''
            return self.command_handler.execute_command(first_word, *args.split())
        
        # If no command matched, use the LLM for a response
        return self.llm_client.get_response(user_input)
    
    def run(self):
        """Run the main application loop."""
        print(f"{Fore.CYAN}Jarvis Voice Assistant{Fore.RESET}")
        print(f"{Fore.YELLOW}Type 'help' for available commands or say 'exit' to quit.{Fore.RESET}")
        
        # Initial greeting
        print(f"\n{Fore.GREEN}Jarvis: {self.greeting}{Fore.RESET}")
        self.speech_engine.speak(self.greeting)
        
        try:
            while True:
                try:
                    # Get user input (voice or text)
                    print(f"\n{Fore.BLUE}Listening... (or type your command){Fore.RESET}")
                    user_input = self.speech_engine.listen()
                    
                    # If no voice input, try to get text input
                    if not user_input:
                        user_input = input(f"{Fore.BLUE}You: {Fore.RESET}")
                    else:
                        print(f"{Fore.BLUE}You: {user_input}{Fore.RESET}")
                    
                    # Process input and get response
                    response = self._process_input(user_input)
                    
                    # Handle exit command
                    if response == "exit":
                        print(f"\n{Fore.GREEN}Jarvis: Goodbye!{Fore.RESET}")
                        self.speech_engine.speak("Goodbye!")
                        break
                    
                    # Print and speak the response if not empty
                    if response:
                        print(f"{Fore.GREEN}Jarvis: {response}{Fore.RESET}")
                        self.speech_engine.speak(response)
                
                except KeyboardInterrupt:
                    print("\nShutting down...")
                    break
                except Exception as e:
                    error_msg = f"An error occurred: {str(e)}"
                    logger.error(error_msg)
                    print(f"{Fore.RED}Error: {error_msg}{Fore.RESET}")
                    self.speech_engine.speak("I'm sorry, I encountered an error. Please try again.")
        
        finally:
            self._cleanup()

if __name__ == "__main__":
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"{Fore.RED}Configuration error: {e}{Fore.RESET}")
        print(f"Please create a .env file based on .env.example and add your API key.")
        sys.exit(1)
    
    # Create and run the assistant
    assistant = VoiceAssistant()
    assistant.run()
