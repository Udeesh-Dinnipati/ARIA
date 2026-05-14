"""
ARIA Voice Engine Module
Handles speech recognition and text-to-speech synthesis
"""

import pyttsx3
from typing import Optional
import logging

# speech_recognition: on Python 3.13+, use SpeechRecognition>=3.12 (standard-aifc, audioop-lts).
try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except Exception:
    SPEECH_RECOGNITION_AVAILABLE = False
    sr = None  # type: ignore[assignment]

# PyAudio: works on Python <=3.13 via wheels; on 3.14 there is usually no wheel (build needs MSVC).
PYAUDIO_AVAILABLE = False
try:
    import pyaudio  # noqa: F401
    PYAUDIO_AVAILABLE = True
except ImportError:
    pass

# sounddevice + PortAudio DLL in the wheel works on Python 3.14 without compiling PyAudio.
SOUNDDEVICE_MIC_AVAILABLE = False
try:
    import sounddevice  # noqa: F401
    import numpy  # noqa: F401
    SOUNDDEVICE_MIC_AVAILABLE = True
except ImportError:
    pass

MICROPHONE_BACKEND: Optional[str] = None
if PYAUDIO_AVAILABLE:
    MICROPHONE_BACKEND = "pyaudio"
elif SOUNDDEVICE_MIC_AVAILABLE:
    MICROPHONE_BACKEND = "sounddevice"

VOICE_INPUT_AVAILABLE = bool(SPEECH_RECOGNITION_AVAILABLE and MICROPHONE_BACKEND is not None)

WAKE_WORD_ALIASES = [
    "hey aria",
    "hey arya",
    "hey area",
    "hey ariaa",
    "okay aria",
    "okay arya",
    "hello aria",
    "hello arya",
]

if SPEECH_RECOGNITION_AVAILABLE:

    class _SoundDeviceStreamAdapter:
        def __init__(self, inp_stream, np_module):
            self._inp = inp_stream
            self._np = np_module

        def read(self, num_frames: int) -> bytes:
            data, _overflowed = self._inp.read(num_frames)
            if data.ndim > 1:
                data = data[:, 0]
            return self._np.ascontiguousarray(data, dtype=self._np.int16).tobytes()

        def close(self) -> None:
            pass

    class SoundDeviceMicrophone(sr.AudioSource):
        """
        AudioSource compatible with speech_recognition.Recognizer.listen,
        using sounddevice instead of PyAudio (needed on Python 3.14 Windows where PyAudio has no wheel).
        """

        def __init__(self, device=None, sample_rate=None, chunk_size=1024):
            import sounddevice as sd
            import numpy as np

            self._sd = sd
            self._np = np
            self.device = device
            if sample_rate is None:
                dev_id = device if device is not None else sd.default.device[0]
                if dev_id is None:
                    raise OSError("No input device index; connect a microphone.")
                info = sd.query_devices(dev_id, "input")
                sr_default = info.get("default_samplerate")
                if not isinstance(sr_default, (float, int)) or sr_default <= 0:
                    sample_rate = 16000
                else:
                    sample_rate = int(sr_default)
            self.SAMPLE_RATE = int(sample_rate)
            self.CHUNK = chunk_size
            self.SAMPLE_WIDTH = 2
            self.stream = None
            self._input_stream = None

        def __enter__(self):
            assert self.stream is None, "This audio source is already inside a context manager"
            self._input_stream = self._sd.InputStream(
                device=self.device,
                channels=1,
                samplerate=self.SAMPLE_RATE,
                dtype="int16",
            )
            self._input_stream.start()
            self.stream = _SoundDeviceStreamAdapter(self._input_stream, self._np)
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            try:
                if self.stream is not None:
                    self.stream.close()
            finally:
                self.stream = None
                if self._input_stream is not None:
                    self._input_stream.stop()
                    self._input_stream.close()
                    self._input_stream = None


class VoiceEngine:
    """
    Manages all voice-related operations for ARIA.
    Handles microphone input, speech recognition, and voice synthesis.
    """

    def __init__(self, rate: int = 150, volume: float = 1.0):
        """
        Initialize the Voice Engine.

        Args:
            rate: Speech rate (words per minute)
            volume: Speech volume (0.0 - 1.0)
        """
        if SPEECH_RECOGNITION_AVAILABLE:
            self.recognizer = sr.Recognizer()
        else:
            self.recognizer = None

        self._mic_backend = MICROPHONE_BACKEND if SPEECH_RECOGNITION_AVAILABLE else None

        self.engine = pyttsx3.init()

        # Configure text-to-speech
        self.engine.setProperty("rate", rate)
        self.engine.setProperty("volume", volume)

        # Get available voices and set to female if available
        voices = self.engine.getProperty("voices") or []
        if len(voices) > 1:
            self.engine.setProperty("voice", voices[1].id)  # Usually female voice

        self.logger = logging.getLogger("VoiceEngine")
        self.is_listening = False
        self.last_wake_phrase: Optional[str] = None

        if not SPEECH_RECOGNITION_AVAILABLE:
            self.logger.warning(
                "SpeechRecognition not available. On Python 3.13+, install: pip install 'SpeechRecognition>=3.12.0'"
            )
            self.logger.warning("Voice mode disabled until fixed; use: python main.py --manual")
        elif self._mic_backend is None:
            self.logger.warning(
                "No microphone backend found. Python 3.14 has no PyAudio wheel on PyPI; "
                "install: pip install sounddevice numpy"
            )
            self.logger.warning("Or use MSVC Build Tools and pip install pyaudio. Until then use: python main.py --manual")
        elif self._mic_backend == "sounddevice":
            self.logger.info(
                "Using sounddevice for microphone input (PyAudio not installed — normal on Python 3.14 Windows)."
            )

    def _microphone_context(self):
        """Context manager compatible with Recognizer.adjust_for_ambient_noise / listen."""
        if self._mic_backend == "pyaudio":
            return sr.Microphone()
        if self._mic_backend == "sounddevice":
            return SoundDeviceMicrophone()
        raise RuntimeError("No microphone backend configured")

    def speak(self, text: str, log: bool = True) -> None:
        """
        Convert text to speech and play it.

        Args:
            text: The text to speak
            log: Whether to log the speech action
        """
        try:
            if log:
                self.logger.info(f"ARIA speaks: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            self.logger.error(f"Error speaking: {e}")

    def listen(self, timeout: int = 10, phrase_time_limit: int = 10) -> Optional[str]:
        """
        Listen for voice input from the microphone.

        Args:
            timeout: Timeout for listening to start (seconds)
            phrase_time_limit: Maximum time to listen for a phrase (seconds)

        Returns:
            Recognized text or None if recognition fails
        """
        if not SPEECH_RECOGNITION_AVAILABLE:
            self.logger.warning("Speech Recognition not available. Use manual input mode.")
            self.speak("Speech recognition is not available. Please use manual input mode.", log=False)
            return None

        if not self._mic_backend:
            self.logger.warning("No microphone backend. Install sounddevice and numpy, or PyAudio.")
            self.speak("Microphone is not available. Use manual input mode or install audio dependencies.", log=False)
            return None

        try:
            self.is_listening = True

            with self._microphone_context() as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)

                self.logger.info("Listening for command...")

                # Listen for audio
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit,
                )

            # Recognize speech using Google Speech Recognition (offline alternative: vosk)
            self.logger.info("Processing audio...")
            text = self.recognizer.recognize_google(audio).lower()
            self.logger.info(f"User said: {text}")

            return text

        except sr.WaitTimeoutError:
            return None

        except sr.UnknownValueError:
            self.logger.warning("Could not understand audio")
            self.speak("I couldn't understand that. Please repeat.", log=False)
            return None

        except sr.RequestError as e:
            self.logger.error(f"Recognition service error: {e}")
            self.speak("There was a problem reaching the speech recognition service.", log=False)
            return None

        except Exception as e:
            self.logger.error(f"Unexpected error during listening: {e}")
            self.speak("An unexpected error occurred.", log=False)
            return None

        finally:
            self.is_listening = False

    def listen_for_wake_word(
        self,
        wake_word: str = "hey aria",
        timeout: int = 10,
    ) -> bool:
        """
        Listen specifically for a wake word.

        Args:
            wake_word: The wake word to listen for
            timeout: Timeout for listening

        Returns:
            True if wake word detected, False otherwise
        """
        if not SPEECH_RECOGNITION_AVAILABLE or not self._mic_backend:
            return False

        self.last_wake_phrase = None
        text = self.listen(timeout=timeout)

        if text is None:
            return False

        text_lower = text.lower()
        for alias in WAKE_WORD_ALIASES:
            if alias in text_lower:
                self.logger.info(f"Wake word detected using alias: {alias}")
                self.last_wake_phrase = text
                return True

        return False

    def listen_for_command(self) -> Optional[str]:
        """
        Listen for a command after wake word has been detected.

        Returns:
            The recognized command or None
        """
        if not SPEECH_RECOGNITION_AVAILABLE or not self._mic_backend:
            return None

        wake_phrase = self.last_wake_phrase or ""
        if wake_phrase:
            wake_phrase_lower = wake_phrase.lower()
            for alias in WAKE_WORD_ALIASES:
                if wake_phrase_lower.startswith(alias):
                    command_text = wake_phrase[len(alias):].strip(' ,.')
                    self.last_wake_phrase = None
                    if command_text:
                        self.logger.info(f"Detected command in wake phrase: {command_text}")
                        return command_text

        return self.listen(timeout=10, phrase_time_limit=15)

    def get_voice_count(self) -> int:
        """Get the number of available voices."""
        voices = self.engine.getProperty("voices") or []
        return len(voices)

    def list_voices(self) -> None:
        """List all available voices."""
        voices = self.engine.getProperty("voices") or []
        for idx, voice in enumerate(voices):
            self.logger.info(f"Voice {idx}: {voice.name} - {voice.id}")
