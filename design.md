### 詳細設計書: PDF文字起こしプログラム

-----

#### 1\. 概要

本ドキュメントは、要求仕様書に記載された「PDF文字起こしプログラム」をPythonで実装するための詳細な設計を記述するものです。Gemini API、PyMuPDF、Pillowライブラリを使用し、PDFから抽出した画像を1ページずつ文字起こしする機能を、\*\*venv（仮想環境）\*\*を利用したクリーンな環境で実現します。

-----

#### 2\. プロジェクト構成

プログラムは以下のファイル構成で実装します。

```
pdf_ocr/
├── .venv/                   # Python仮想環境
├── pdf_ocr                  # 実行可能シェルスクリプト
├── main.py
├── api_client.py
├── pdf_processor.py
├── config_manager.py
├── api_key.json
├── config.json
└── requirements.txt         # 依存ライブラリ一覧
```

  * **`.venv/`**: Python仮想環境のディレクトリ。
  * **`pdf_ocr`**: 実行可能シェルスクリプト。**仮想環境を有効にしてから`main.py`を呼び出します。**
  * **`main.py`**: プログラムのエントリーポイント。ユーザーとの対話、全体の処理フローを制御します。
  * **`api_client.py`**: Gemini APIとの通信を専門に担当するモジュール。
  * **`pdf_processor.py`**: PDFファイルからページごとの画像を抽出する処理を専門に担当するモジュール。
  * **`config_manager.py`**: APIキーやドメイン設定といった各種設定ファイルの読み書きを管理するモジュール。
  * **`api_key.json`**: Gemini APIキーを格納するファイル。
  * **`config.json`**: ドメインのデフォルト値を格納するファイル。
  * **`requirements.txt`**: プロジェクトで必要なPythonライブラリを記載するファイル。

-----

#### 3\. 開発・実行手順（venv利用）

venvを利用する場合、以下の手順で環境構築と実行を行います。

1.  **プロジェクトディレクトリの作成と移動**

    ```bash
    mkdir pdf_ocr
    cd pdf_ocr
    ```

2.  **仮想環境の作成と有効化**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

      * これで、`.venv`ディレクトリ内に隔離されたPython環境が構築されます。

3.  **`requirements.txt`の作成**

      * 以下の内容で`requirements.txt`ファイルを作成します。

    <!-- end list -->

    ```
    google-generativeai
    PyMuPDF
    Pillow
    ```

4.  **ライブラリのインストール**

      * `requirements.txt`に記載されたライブラリを、仮想環境内にインストールします。

    <!-- end list -->

    ```bash
    pip install -r requirements.txt
    ```

5.  **`pdf_ocr`スクリプトの修正**

      * 実行スクリプト`pdf_ocr`は、`main.py`を直接呼び出す前に、**仮想環境を有効化する**必要があります。

    <!-- end list -->

    ```bash
    #!/bin/bash

    # 仮想環境を有効化
    source "$(dirname "$0")/.venv/bin/activate"

    # Pythonスクリプトを実行
    python main.py

    # 仮想環境を無効化（オプション）
    # deactivate
    ```

      * スクリプトに実行権限を付与します。

    <!-- end list -->

    ```bash
    chmod +x pdf_ocr
    ```

6.  **プログラムの実行**

      * 仮想環境を意識することなく、`./pdf_ocr`でプログラムを実行できます。

    <!-- end list -->

    ```bash
    ./pdf_ocr
    ```

-----

#### 4\. モジュール設計と役割分担

venvの使用により、他のモジュールの設計や役割分担に変更はありません。

#### 5\. データ構造

venvの使用により、データ構造に変更はありません。

#### 6\. 処理フロー

venvの使用により、処理フローに変更はありません。

#### 7\. 実装上の注意点

  * venvを使用することで、ライブラリのバージョン衝突や、システム全体への影響を心配する必要がなくなります。
  * `.venv`ディレクトリはGitなどのバージョン管理システムに追加しないよう、`.gitignore`ファイルに追記することを推奨します。
  * **シェルスクリプト`pdf_ocr`は、仮想環境を有効化してからPythonスクリプトを実行する**という重要な役割を担うようになりました。この部分を正確に実装してください。