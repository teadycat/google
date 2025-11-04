import os
from google import genai
from google.genai import types

# !! YOUR_GEMINI_API_KEY를 당신의 실제 API 키로 교체해야 합니다.
GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY' 

# API 키 유효성 검사 (실제 키로 교체했는지 확인)
if GEMINI_API_KEY == 'YOUR_GEMINI_API_KEY':
    print("오류: 'YOUR_GEMINI_API_KEY'를 실제 Gemini API 키로 교체해야 합니다.")
    exit()

def generate_emoji_for_goal(goal: str, api_key: str) -> str:
    try:
        client = genai.Client(api_key=api_key)

        # 시스템 명령: 이모지 하나만 응답하도록 강력하게 지시
        system_instruction = (
            "You are an emoji specialist. Analyze the user's goal and respond *only* "
            "with the single, most relevant emoji (Unicode character) that represents that goal. "
            "If you cannot find a highly relevant emoji, use a default emoji like '❓' or '🎯'. "
            "Do not include any other text, explanation, or punctuation."
        )
        
        # 안전 설정 완화 (응답 차단 방지)
        safety_settings = [
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_HARASSMENT,
                threshold=types.HarmBlockThreshold.BLOCK_NONE
            ),
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
                threshold=types.HarmBlockThreshold.BLOCK_NONE
            ),
        ]

        config = types.GenerateContentConfig(
            system_instruction=system_instruction,
            safety_settings=safety_settings
        )

        # Gemini 모델 호출
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[goal],
            config=config,
        )

        # 응답 안전성 검사
        if response and response.text:
            return response.text.strip()
        else:
            # 텍스트가 비어있을 경우 디버그 정보 출력 및 '?' 반환
            print(f"\n[디버그] 응답 텍스트가 비어있음. Finish Reason: {response.candidates[0].finish_reason if response.candidates else 'N/A'}")
            return "?"

    except Exception as e:
        return f" API 통신 중 오류 발생: {e}"

# --- 실행 부분 ---
if __name__ == "__main__":
    
    print("\n" + "=" * 50)
    print(" Gemini API를 사용한 목표에 대응하는 이모티콘 생성기")
    print("=" * 50)
    
    user_goal = input("➡️ 새로운 목표를 입력하세요: ")

    if user_goal:
        print("\n" + "잠시만 기다려주세요...")
        emoji = generate_emoji_for_goal(user_goal, GEMINI_API_KEY)
        
        print("\n" + "=" * 40)
        print(f"입력한 목표: {user_goal}")
        print(f"대응하는 이모티콘: {emoji}")
        print("=" * 40)
    else:
        print("목표를 입력해야 합니다. 프로그램을 종료합니다.")