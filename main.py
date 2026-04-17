import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import speech_recognition as sr

def record_audio(duration=5, rate=16000, chunk=1024):
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=rate,
                    input=True,
                    frames_buffer=chunk)

    print("Recording...")
    frames = []
    for _ in range(int(rate / chunk * duration)):
        data = stream.read(chunk)
        frames.append(data)

    print("Recording finished.")
    stream.stop_stream()
    stream.close()
    p.terminate()

    audio_data = b''.join(frames)
    audio_np = np.frombuffer(audio_data, dtype=np.int16)
    return audio_data, audio_np, rate

def waveform(audio_np, rate):
    plt.figure(figsize=(10, 4))
    plt.plot(audio_np)
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.show()

def speech_to_text(audio_data, rate):
    recognizer = sr.Recognizer()
    audio = sr.AudioData(audio_data, rate, 2)
    try:
        text = recognizer.recognize_google(audio)
        print("Google Speech Recognition thinks you said:")
        print(text)
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio.")
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")

if __name__ == "__main__":
    audio_data, audio_np, rate = record_audio(duration=5)
    waveform(audio_np, rate)
    speech_to_text(audio_data, rate)