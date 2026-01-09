import threading
import sys
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import speech_recognition as sr
from speech_recognition import AudioData
stop_event = threading.Event()
def wait_for_enter():
    input("Press Enter to stop recording...\n")
    stop_event.set()
def record_audio():
    p=pyaudio.PyAudio()
    stream=p.open(format=pyaudio.paInt16,
                  channels=1,
                  rate=44100,
                  input=True,
                  frames_per_buffer=1024)
    frames=[]
    threading.Thread(target=wait_for_enter).start()
    while not stop_event.is_set():
        data=stream.read(1024)
        frames.append(data)
    stream.stop_stream()
    stream.close()
    width=p.get_sample_size(pyaudio.paInt16)
    p.terminate()
    audio_data=b''.join(frames)
    return audio_data, width
def analyze_audio(data,rate,width):
    audio_array=np.frombuffer(data,dtype=np.int16)
    return {"audio_array": audio_array, "rate": rate, "width": width, "duration": len(audio_array)/rate,"avg_volume": np.mean(np.abs(audio_array)),"max_volume": np.max(np.abs(audio_array))}
def transcribe_audio(data,rate,width):
    recognizer=sr.Recognizer()
    audio_data=AudioData(data,rate,width)
    try:
        text=recognizer.recognize_google(audio_data)
        return text
    except sr.UnknownValueError:
        return "Could not understand audio"
    except sr.RequestError as e:
        return f"Could not request results; {e}"
def desplay_analysis(analysis):
    print(f"Duration: {analysis['duration']:.2f} seconds")
    print(f"Average Volume: {analysis['avg_volume']:.2f}")
    print(f"Max Volume: {analysis['max_volume']}")
def compare_audios(analysis1, analysis2):
    print("Comparison of Audio Recordings:")
    print(f"Duration 1: {analysis1['duration']:.2f}s vs Duration 2: {analysis2['duration']:.2f}s")
    print(f"Average Volume 1: {analysis1['avg_volume']:.2f} vs Average Volume 2: {analysis2['avg_volume']:.2f}")
    print(f"Max Volume 1: {analysis1['max_volume']} vs Max Volume 2: {analysis2['max_volume']}")
def plot_waveform(data,rate,width):
    audio_array=np.frombuffer(data,dtype=np.int16)
    time=np.linspace(0,len(audio_array)/rate,len(audio_array))
    plt.figure(figsize=(10,4))
    plt.plot(time,audio_array)
    plt.title("Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
def main():
    print("Recording Audio 1:")
    data1, width1 = record_audio()
    rate1 = 44100
    analysis1 = analyze_audio(data1, rate1, width1)
    desplay_analysis(analysis1)
    transcription1 = transcribe_audio(data1, rate1, width1)
    print(f"Transcription 1: {transcription1}\n")
    plot_waveform(data1, rate1, width1)     
    print("Recording Audio 2:")
    data2, width2 = record_audio()
    rate2 = 44100
    analysis2 = analyze_audio(data2, rate2, width2)
    desplay_analysis(analysis2)
    transcription2 = transcribe_audio(data2, rate2, width2)
    print(f"Transcription 2: {transcription2}\n")                                                                                                                                                                        