import numpy as np
import scipy.io.wavfile as wavfile
import matplotlib.pyplot as plt
import wave
audio_path ='C:/Users/admin/Desktop/DAV/files/sample_audio.wav'
try:
    with wave.open(audio_path, 'rb') as w:
        print("Audio read using wave module:")
        print("Channels: ", w.getnchannels())
        print("Width: ", w.getsampwidth())
        print("Sample rate: ", w.getframerate())
        print("Number of frames: ", w.getnframes())
        print(f"Duration: {w.getnframes() / w.getframerate():.2f} seconds")
except wave.Error as e:
    print(e)
except FileNotFoundError:
    print("Audio file not found, please check the path")


