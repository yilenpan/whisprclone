import sounddevice as sd
import numpy as np
import whisper

model = whisper.load_model("base")
SAMPLE_RATE = 16000
CHUNK_SECONDS = 5

print("Recording... Ctrl+C to stop")
try:
    while True:
        audio = sd.rec(int(CHUNK_SECONDS * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='float32')
        sd.wait()
        audio = audio.flatten()
        result = model.transcribe(audio, fp16=False)
        print(result["text"])
except KeyboardInterrupt:
    print("\nStopped")
