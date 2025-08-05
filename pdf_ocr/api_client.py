import google.generativeai as genai
from PIL import Image
import time

class GeminiClient:
    """
    Gemini APIとの通信を管理するクライアント。
    """
    def __init__(self, api_key, model_name):
        """
        APIキーとモデル名でGeminiクライアントを初期化します。
        """
        try:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(model_name)
            print(f"使用するモデル: {model_name}")
        except Exception as e:
            raise ValueError(f"Gemini APIの初期化に失敗しました (モデル: {model_name}): {e}")

    def ocr_image(self, image: Image, domain_prompt: str, retries=3, delay=5):
        """
        画像とドメインプロンプトをAPIに送信し、文字起こし結果を取得します。
        API呼び出しが失敗した場合、指定された回数リトライします。

        Args:
            image (PIL.Image): 文字起こし対象の画像。
            domain_prompt (str): 文脈を指定するドメインプロンプト。
            retries (int): リトライ回数。
            delay (int): リトライ時の待機時間（秒）。

        Returns:
            str: 文字起こしされたテキスト、またはエラーメッセージ。
        """
        prompt = [
            f"これは「{domain_prompt}」に関する文書の1ページです。書かれているテキストをすべて正確に書き出してください。レイアウトを維持し、改行も再現してください。",
            image
        ]
        
        for attempt in range(retries):
            try:
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"警告: API呼び出しに失敗しました (試行 {attempt + 1}/{retries}): {e}")
                if attempt < retries - 1:
                    print(f"{delay}秒待機してリトライします...")
                    time.sleep(delay)
                else:
                    return f"エラー: API呼び出しに{retries}回失敗しました。処理を中断します。"
