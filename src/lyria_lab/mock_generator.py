from pathlib import Path
import json
import time

def mock_generate_music(prompt: str, out_dir="outputs/mock"):
    Path(out_dir).mkdir(parents=True, exist_ok=True)

    ts = int(time.time())
    audio_path = Path(out_dir) / f"{ts}.mp3"
    meta_path = Path(out_dir) / f"{ts}.json"

    # 더미 파일
    audio_path.write_bytes(b"FAKE_MP3_BYTES")

    metadata = {
        "provider": "mock",
        "prompt": prompt,
        "status": "completed",
        "audio_path": str(audio_path),
    }
    meta_path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    return metadata