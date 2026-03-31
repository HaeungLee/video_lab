import os
import json
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

def generate_media_stream(prompt: str, model: str = "google/lyria-3-clip-preview", out_filename="output.mp3"):
    """
    스트리밍 방식으로 OpenRouter 멀티모달 API를 호출하여, 
    응답에 포함된 오디오 청크(chunk)를 조립해 음원 파일로 저장합니다.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        print("[오류] OPENROUTER_API_KEY 환경 변수가 설정되지 않았습니다.")
        return None

    print(f"[{model}] 스트리밍 생성 요청 중...")
    print(f"프롬프트: {prompt}")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/video_lab",
        "X-Title": "Video Lab"
    }

    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "modalities": ["text", "audio"],
        "audio": {
            "format": "mp3"
        },
        "stream": True
    }

    url = "https://openrouter.ai/api/v1/chat/completions"
    
    print("\n[API 스트리밍 연결 완료. 청크 수신 대기 중...]")
    
    try:
        response = requests.post(url, headers=headers, json=payload, stream=True, timeout=600)
    except Exception as e:
        print(f"\n[네트워크 에러]: {e}")
        return None
        
    if response.status_code != 200:
        print(f"\n[API 호출 에러 발생]: HTTP {response.status_code}")
        print(response.text)
        return None

    audio_chunks = []
    text_chunks = []

    print("--- 실시간 텍스트 (가사/구조) ---")
    
    for line in response.iter_lines():
        if not line:
            continue
            
        s = line.decode("utf-8")
        if not s.startswith("data: "):
            continue
            
        data = s[6:]
        if data == "[DONE]":
            break
            
        try:
            chunk = json.loads(data)
            if not chunk.get("choices"):
                continue
                
            delta = chunk["choices"][0].get("delta", {})

            # 오디오 청크 누적
            if "audio" in delta and delta["audio"].get("data"):
                audio_chunks.append(delta["audio"]["data"])

            # 텍스트 청크 출력 및 누적
            if "content" in delta and delta["content"]:
                text_chunks.append(delta["content"])
                print(delta["content"], end="", flush=True)
                
        except json.JSONDecodeError:
            pass

    print("\n\n--- 스트리밍 수신 종료 ---")

    if audio_chunks:
        audio_bytes = base64.b64decode("".join(audio_chunks))
        with open(out_filename, "wb") as f:
            f.write(audio_bytes)
        print(f"🚀 [성공] 실제 오디오 스트림 결합 완료! 영상 클립이 '{out_filename}' 경로에 저장되었습니다!")
        return out_filename
    else:
        print("[알림] 오디오 청크가 한 번도 수신되지 않았습니다.")
        return None

# 비디오 처리를 위한 추상화 아키텍처 (사용자 요구사항 반영)
class VideoGenerator:
    def submit(self, prompt: str, duration: int = 8) -> str:
        """job_id 반환"""
        raise NotImplementedError

    def poll(self, job_id: str) -> dict:
        """status, asset_url 반환"""
        raise NotImplementedError

    def download(self, asset_url: str, out_path: str) -> str:
        raise NotImplementedError

if __name__ == "__main__":
    generate_media_stream("Soft piano music", out_filename="test_output.mp3")
