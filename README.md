# Whisperclone

Simple mic-to-text transcription. No server, just direct microphone → model → terminal.

## Setup

```bash
sudo apt-get install portaudio19-dev
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Whisper (direct transcription)
```bash
python transcribe_whisper.py
```
Records 5-second chunks, transcribes with Whisper base model, prints exact text.

### Qwen2-Audio (semantic/intent)
```bash
python transcribe_qwen2audio.py            # full precision (~16GB VRAM)
python transcribe_qwen2audio.py --quantize  # 4-bit (~5GB VRAM)
```
Records 5-second chunks, extracts intent/meaning using Qwen2-Audio-7B.

**Note:** First run downloads ~15GB model from HuggingFace.

## Controls

- Speak into your microphone
- Output appears in terminal
- `Ctrl+C` to stop
