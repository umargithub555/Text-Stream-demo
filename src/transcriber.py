import json
import logging
from vosk import Model, KaldiRecognizer

logger = logging.getLogger(__name__)

class VoskTranscriber:
    """
    Wraps the Vosk API to transcribe audio chunks.
    """
    def __init__(self, model_path="model", sample_rate=16000):
        self.model_path = model_path
        self.sample_rate = sample_rate
        self.model = None
        self.recognizer = None
        
        self._load_model()

    def _load_model(self):
        try:
            logger.info(f"Loading Vosk model from '{self.model_path}'...")
            self.model = Model(self.model_path)
            self.recognizer = KaldiRecognizer(self.model, self.sample_rate)
            logger.info("Vosk model loaded successfully.")
        except Exception as e:
            logger.critical(f"Failed to load Vosk model: {e}")
            logger.critical(f"Please ensure the folder '{self.model_path}' exists and contains a valid Vosk model.")
            raise

    def process_chunk(self, data):
        """
        Processes a chunk of audio data.
        Returns the text string if a complete sentence is recognized, 
        or partial text if available (optional).
        """
        if self.recognizer.AcceptWaveform(data):
            result = json.loads(self.recognizer.Result())
            text = result.get('text', '')
            if text:
                return text
        else:
            # We can also get partial results if we want, but for now let's stick to final results
            # partial = json.loads(self.recognizer.PartialResult())
            pass
        return None

    def get_final_result(self):
        """Get the remaining text after stream ends."""
        result = json.loads(self.recognizer.FinalResult())
        return result.get('text', '')
