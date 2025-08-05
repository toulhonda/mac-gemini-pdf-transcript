import fitz  # PyMuPDF
from PIL import Image
import io

def extract_images_from_pdf(pdf_path):
    """
    PDFファイルを開き、各ページをPillowのImageオブジェクトに変換するジェネレータ。

    Args:
        pdf_path (str): 処理対象のPDFファイルパス。

    Yields:
        tuple: (現在のページ番号, 総ページ数, PIL.Imageオブジェクト)
    """
    try:
        doc = fitz.open(pdf_path)
    except fitz.errors.FileNotFoundError:
        print(f"エラー: PDFファイルが見つかりません: {pdf_path}")
        return
    except Exception as e:
        print(f"エラー: PDFファイルを開けませんでした: {e}")
        return

    total_pages = len(doc)
    for page_num in range(total_pages):
        try:
            page = doc.load_page(page_num)
            # 高解像度で画像を取得 (DPI=300)
            pix = page.get_pixmap(dpi=300)
            img_bytes = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_bytes))
            yield page_num + 1, total_pages, image
        except Exception as e:
            print(f"エラー: {page_num + 1}ページ目の処理中にエラーが発生しました: {e}")
            continue
    
    doc.close()
