import sys
import os

# 부모 디렉토리의 openrouter_runner.py를 import하기 위해 sys.path에 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openrouter_runner import generate_media_stream

def run_lyria_experiment():
    """
    구글 Lyria 3 Clip Preview 전용 스트리밍 실험 코드.
    30초 제한에 맞는 음악 생성을 테스트합니다.
    """
    target_model = "google/lyria-3-clip-preview"
    
    prompt = "Create a 30-second cinematic ambient music track with soft piano and distant choir."
    
    print(f"========== Lyria (Clip) 전용 실험실 시작 ==========")
    print(f"테스트 모델: {target_model}")
    print(f"목표: 30초 클립 생성 및 mp3 파일 바이너리 스트리밍 저장")
    print("-" * 40)
    
    # 스트리밍 방식 호출 및 lyria_clip.mp3 로 저장
    generate_media_stream(prompt=prompt, model=target_model, out_filename="lyria_clip.mp3")
    
    print("-" * 40)
    print("비디오 모델 인터페이스 확장은 완료 후 진행 예정.")
    print("============================================")

if __name__ == "__main__":
    run_lyria_experiment()
