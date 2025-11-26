import os
from pathlib import Path
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).parent

# Configuration class
class Config:
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    
    # Speech Configuration
    VOICE_RATE = int(os.getenv('VOICE_RATE', 200))
    VOICE_VOLUME = float(os.getenv('VOICE_VOLUME', 0.9))
    
    # Application Configuration
    DEFAULT_BROWSER = os.getenv('DEFAULT_BROWSER', 'chrome')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

    @classmethod
    def validate(cls):
        """Validate required configurations."""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in .env file")

# Configure logging
def setup_logging():
    """Configure application logging."""
    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(BASE_DIR / 'voice_assistant.log')
        ]
    )
    return logging.getLogger(__name__)

# Initialize logger
logger = setup_logging()
