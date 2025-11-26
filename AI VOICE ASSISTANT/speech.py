import speech_recognition as sr
import pyttsx3
import logging
from config import Config, logger
import sys

class SpeechEngine:
    """Handles speech recognition and text-to-speech functionality."""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', Config.VOICE_RATE)
        self.engine.setProperty('volume', Config.VOICE_VOLUME)
        
        # Configure voices (prioritize female voice if available)
        voices = self.engine.getProperty('voices')
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)  # Try to use female voice
        else:
            self.engine.setProperty('voice', voices[0].id)
    
    def listen(self) -> str:
        """Listen to microphone input and convert to text."""
        with sr.Microphone() as source:
            logger.info("Listening...")
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                text = self.recognizer.recognize_google(audio)
                logger.info(f"Recognized: {text}")
                return text.lower()
            except sr.WaitTimeoutError:
                logger.warning("Listening timed out")
                return ""
            except sr.UnknownValueError:
                logger.warning("Could not understand audio")
                return ""
            except sr.RequestError as e:
                logger.error(f"Could not request results; {e}")
                return ""
            except Exception as e:
                logger.error(f"Error in speech recognition: {e}")
                return ""
    
    def speak(self, text: str):
        """Convert text to speech and speak it out."""
        try:
            logger.info(f"Speaking: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"Error in text-to-speech: {e}")
            print(f"Assistant: {text}")
    
    def __del__(self):
        """Clean up resources."""
        try:
            self.engine.stop()
        except:
            pass
