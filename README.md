# GitHub Actions Example - Django API with CI/CD

このプロジェクトは、GitHub Actions を活用した CI/CD パイプラインの実装例です。

## 概要

Django REST Framework で実装されたシンプルな「Hello World」API に対して、以下の自動化を行います：

- **ユニットテスト**: pytest による自動実行
- **Linting**: flake8 による PEP 8 準拠チェック
- **コード整形**: Black による自動フォーマット検証

## プロジェクト構成

```
.
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions ワークフロー設定
├── myproject/                      # Django プロジェクト設定
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api/                            # Django アプリケーション
│   ├── __init__.py
│   ├── apps.py
│   ├── views.py                   # API ビュー実装
│   ├── urls.py
│   └── tests.py                   # テストコード
├── manage.py
├── requirements.txt                # Python 依存パッケージ
├── pytest.ini                      # pytest 設定
├── setup.cfg                       # flake8/Black 設定
└── README.md
```

## セットアップ

### 1. 仮想環境の作成と有効化

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 2. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 3. Django マイグレーション（必要に応じて）

```bash
python manage.py migrate
```

## 実行方法

### ローカルでのテスト実行

```bash
pytest
```

詳細な出力を見たい場合：
```bash
pytest -v
```

### Lint チェック

```bash
flake8 api/ myproject/
```

### コード整形の確認

```bash
black --check api/ myproject/
```

コードを実際に整形したい場合：
```bash
black api/ myproject/
```

### API の動作確認

開発サーバーを起動：
```bash
python manage.py runserver
```

API にアクセス：
```bash
curl http://localhost:8000/api/hello
```

期待される応答：
```json
{"message": "Hello, World!"}
```

## GitHub Actions ワークフロー

`push` または `pull_request` イベント時に自動実行されます。

### ワークフローの流れ

1. **コードのチェックアウト**：`actions/checkout@v4`
2. **Python 環境のセットアップ**：複数のバージョン（3.10, 3.11）でテスト
3. **依存パッケージのインストール**：pip キャッシング有効
4. **Lint 実行**：`flake8` で PEP 8 準拠をチェック
5. **コード整形チェック**：`black --check` でフォーマット確認
6. **テスト実行**：`pytest` でユニットテストを実行

いずれかのステップが失敗すると、ワークフロー全体が **失敗扱い** になります。

## テストについて

### テストファイル：[api/tests.py](api/tests.py)

以下のテストケースを含みます：

- `test_hello_endpoint_returns_200`: ステータスコード 200 の確認
- `test_hello_endpoint_returns_json`: JSON レスポンスの確認
- `test_hello_endpoint_message_content`: メッセージ内容の確認
- `test_hello_endpoint_only_accepts_get`: POST リクエストの拒否確認

### テスト実行

```bash
pytest -v
```

### テストカバレッジ確認（オプション）

```bash
pip install pytest-cov
pytest --cov=api --cov=myproject
```

## コードスタイルガイド

このプロジェクトでは以下のスタイルに従います：

- **行長**: 88 文字（Black のデフォルト）
- **命名規則**: PEP 8 に準拠
- **インポート**: `isort` で整理（オプション）

## トラブルシューティング

### `pytest: command not found`

依存パッケージがインストールされていません：
```bash
pip install -r requirements.txt
```

### Black や flake8 で不合格になる

自動的にコードを整形：
```bash
black api/ myproject/
```

その後、flake8 を再度実行して確認。

### Django 設定エラー

`DJANGO_SETTINGS_MODULE` が正しく設定されているか確認：
```bash
echo $DJANGO_SETTINGS_MODULE
```

## 対応 Python バージョン

- Python 3.10
- Python 3.11

## ライセンス

MIT License

## 参考資料

- [Django 公式ドキュメント](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [pytest ドキュメント](https://docs.pytest.org/)
- [GitHub Actions ドキュメント](https://docs.github.com/ja/actions)
