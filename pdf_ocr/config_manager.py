import json
from pathlib import Path

# このファイルがあるディレクトリを基準にパスを構築
CONFIG_DIR = Path(__file__).parent.resolve()
API_KEY_FILE = CONFIG_DIR / "api_key.json"
CONFIG_FILE = CONFIG_DIR / "config.json"

def get_api_settings():
    """
    api_key.jsonからAPIキーとモデル名を読み込みます。

    Returns:
        tuple: (api_key, model_name) or (None, None)
    """
    if not API_KEY_FILE.exists():
        print("エラー: api_key.jsonが見つかりません。")
        print("api_key.json.templateをコピーして、ご自身のAPIキーを設定してください。")
        return None, None
    try:
        with open(API_KEY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            api_key = data.get("gemini_api_key")
            model_name = data.get("model_name", "gemini-pro-vision") # デフォルト値を設定

            if not api_key or api_key == "YOUR_API_KEY_HERE":
                print("エラー: api_key.jsonに有効なGemini APIキーが設定されていません。")
                return None, None
            
            if not model_name:
                print("警告: model_nameがapi_key.jsonに設定されていません。デフォルトの'gemini-pro-vision'を使用します。")
                model_name = "gemini-pro-vision"

            return api_key, model_name
    except (json.JSONDecodeError, Exception) as e:
        print(f"エラー: api_key.jsonの読み込み中にエラーが発生しました: {e}")
        return None, None

def get_config():
    """
    config.jsonから設定を読み込みます。
    ファイルが存在しない場合はデフォルト設定を返します。
    """
    if not CONFIG_FILE.exists():
        return {"default_domain": ""}
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, Exception) as e:
        print(f"警告: config.jsonの読み込みに失敗しました。デフォルト設定を使用します。: {e}")
        return {"default_domain": ""}

def save_config(config):
    """
    設定をconfig.jsonに保存します。
    """
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"警告: 設定の保存に失敗しました: {e}")
