import google.generativeai as genai

class GeminiService:

    def __init__(self, key, version):
        # api_key = 'AIzaSyDKVOyY4Lds4PqNLzXedZlzI6veDORY50I'
        if key:
            genai.configure(api_key=key)
            self.model = genai.GenerativeModel(version)
            self.use_gemini = True
        else:
            self.use_gemini = False
            print("Gemini API 키가 없습니다. 기본 키워드 기반 답변을 사용합니다.")

        # 간단한 템플릿 기반 답변 시스템을 fallback으로 유지
        self.use_simple_mode = not self.use_gemini


    def generate_answer_gemini(self, question: str) -> str:
        return ""