
from faster_whisper import WhisperModel
from pathlib import Path
import time
import sys

BASE_DIR = Path(__file__).resolve().parent

if len(sys.argv) < 2:
    print("Please provide an audio filename.")
    sys.exit(1)

audio_file = Path(sys.argv[1])

if not audio_file.is_file():
    print("Audio file not found:", audio_file)
    sys.exit(1)

print("Loading Whisper Base...")

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8",
    cpu_threads=4,
    download_root=str(BASE_DIR / "models"),
    local_files_only=True
)

print("Model loaded successfully!")
print("Processing audio...")

start = time.time()

segments, info = model.transcribe(
    str(audio_file),

    # Force Urdu instead of automatic detection
    language="ur",

    task="transcribe",
    beam_size=5,
    best_of=5,
    temperature=0.0,
    vad_filter=True,
    condition_on_previous_text=False,

    # Financial vocabulary guidance
    initial_prompt=(
        "پاکستانی روپے، آمدنی، اخراجات، "
        "پیٹرول، گروسری، کیش، بینک، "
        "کارڈ، تنخواہ، بجلی کا بل۔ "
        "Petrol, grocery, cash, card, salary, "
        "expense, income, bank transfer."
    )
)

transcript = " ".join(
    segment.text.strip()
    for segment in segments
)

print("\n========== ASR RESULT ==========")
print("Language:", info.language)
print("Transcription:", transcript)
print("Processing time:",
      round(time.time() - start, 2), "seconds")
print("================================")
