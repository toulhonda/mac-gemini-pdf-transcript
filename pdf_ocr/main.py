import sys
from pathlib import Path
import shutil

from config_manager import get_api_settings, get_config, save_config
from api_client import GeminiClient
from pdf_processor import extract_images_from_pdf

def get_pdf_path_from_user():
    """
    ユーザーに対話形式でPDFファイルのパスを問い合わせます。
    ドラッグ＆ドロップされたパスのクォートを削除します。
    """
    while True:
        raw_path = input("処理対象のPDFファイルパスを入力してください（ファイルをターミナルにドラッグ＆ドロップできます）：\n> ")
        # ドラッグ＆ドロップ時に付与されるシングル/ダブルクォートや前後の空白を削除
        cleaned_path = raw_path.strip().strip("'")
        pdf_path = Path(cleaned_path)
        
        if pdf_path.exists() and pdf_path.is_file() and pdf_path.suffix.lower() == '.pdf':
            return pdf_path
        else:
            print("エラー: 有効なPDFファイルパスではありません。もう一度入力してください。")

def main():
    """
    プログラムのメイン処理。
    """
    # 1. API設定の読み込み
    api_key, model_name = get_api_settings()
    if not api_key:
        sys.exit(1) # APIキーがなければ終了
    
    print("Gemini APIキーを正常に読み込みました。")
    
    try:
        client = GeminiClient(api_key, model_name)
    except ValueError as e:
        print(f"エラー: {e}")
        sys.exit(1)

    # 2. 設定の読み込み
    config = get_config()
    
    # 3. PDFファイルのパスを入力
    pdf_path = get_pdf_path_from_user()

    # 4. 文字起こしドメインの指定
    previous_domain = config.get("default_domain", "")
    domain_prompt = input(f"前回のドメイン: [{previous_domain}]\nPDFのドメインを指定してください（Enterで再利用）：\n> ").strip()
    if not domain_prompt:
        domain_prompt = previous_domain
    
    # 今回のドメインを保存
    config["default_domain"] = domain_prompt
    save_config(config)

    # 5. 出力ファイルの準備
    output_txt_path = pdf_path.with_suffix('.txt')
    print(f"出力ファイル: {output_txt_path}")

    # 6. PDF処理と文字起こし
    try:
        with open(output_txt_path, "w", encoding="utf-8") as output_file:
            image_generator = extract_images_from_pdf(pdf_path)
            if not image_generator:
                sys.exit(1)

            for current_page, total_pages, image in image_generator:
                print(f"Processing page {current_page} of {total_pages}...")
                
                # APIで文字起こし
                transcribed_text = client.ocr_image(image, domain_prompt)
                
                # 結果をコンソールとファイルに出力
                print(transcribed_text)
                output_file.write(f"--- Page {current_page} ---\n")
                output_file.write(transcribed_text)
                output_file.write("\n\n")
                
                # メモリ解放（念のため）
                del image

    except Exception as e:
        print(f"エラー: ファイル処理中に予期せぬエラーが発生しました: {e}")
        sys.exit(1)

    print("-" * 20)
    print("文字起こしが完了しました。")
    print(f"出力ファイル: {output_txt_path}")

if __name__ == "__main__":
    main()