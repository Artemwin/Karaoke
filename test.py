import sounddevice as sd
import numpy as np

fs = 44100
seconds = 3

print("Записую...")
recording = sd.rec(int(seconds*fs),samplerate=fs,channels=1,dtype='int16')
sd.wait()
print("Відтворю...")
sd.play(recording,fs)
sd.wait()

