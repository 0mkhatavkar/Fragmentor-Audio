import librosa
import numpy as np

def load_audio(file_path, sr=22050, duration=None, offset=0.0):
    """Loads audio file and returns time series and sampling rate."""
    try:
        y, sr = librosa.load(file_path, sr=sr, duration=duration, offset=offset)
        return y, sr
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return None, None

def generate_spectrogram(y, sr, n_fft=2048, hop_length=512):
    """Generates a spectrogram from the audio signal."""
    D = librosa.stft(y, n_fft=n_fft, hop_length=hop_length)
    S_db = librosa.amplitude_to_db(np.abs(D), ref=np.max)
    return S_db
