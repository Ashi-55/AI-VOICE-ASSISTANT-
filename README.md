# AI Voice Assistant

A Python-based voice assistant that can understand voice commands, process natural language, and perform various tasks through voice interaction.

## Features

- Voice recognition for hands-free operation
- Text-to-speech for audible responses
- Integration with OpenAI for natural language processing
- Command handling system
- Cross-platform compatibility (with Windows-specific optimizations)
- Graceful shutdown and resource cleanup

## Prerequisites

- Python 3.8 or higher
- Windows OS (for full functionality)
- Microphone and speakers/headphones
- OpenAI API key

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd AI-VOICE-ASSISTANT
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

1. Run the main script:
   ```bash
   python main.py
   ```

2. The assistant will greet you and wait for your command.

3. Speak your command when prompted or type it in the console.

4. To exit, say or type any of these phrases: "exit", "goodbye", "bye", "quit", or "shut down".

## Available Commands

The assistant supports various voice commands including:

- General conversation and questions
- Web searches
- System operations
- And more... (customize based on your implementation)

## Configuration

Edit the `config.py` file to customize the assistant's behavior, including:
- Speech recognition settings
- Voice preferences
- Command configurations

## Development

### Project Structure

- `main.py` - Main application entry point
- `config.py` - Configuration settings
- `commands.py` - Command handling logic
- `llm_client.py` - Language model integration
- `speech.py` - Speech recognition and synthesis
- `requirements.txt` - Project dependencies

### Adding New Commands

1. Add your command handler in `commands.py`
2. Register the command in the `CommandHandler` class
3. The assistant will automatically recognize the new command

## Troubleshooting

- **No module named 'win32com.gen_py'**
  ```bash
  python -m pip install pywin32
  ```

- **Speech recognition not working**
  - Ensure your microphone is properly connected
  - Check your system's audio settings
  - Try running the application as administrator

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with Python and OpenAI
- Uses SpeechRecognition for voice input
- Text-to-speech powered by pyttsx3
