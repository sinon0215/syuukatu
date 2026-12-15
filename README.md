# 就活支援システム（jsmsystem）

## 1. プロジェクト概要

就職活動を効率的に管理・支援するためのWebシステムです。

### 使用技術

| 分類 | 技術 |
|---|---|
| OS | Ubuntu 24.04 LTS（WSL2） |
| 開発環境 | Visual Studio Code |
| バックエンド | Python / FastAPI |
| APIサーバー | Uvicorn |
| フロントエンド | HTML / CSS / JavaScript |
| CSSフレームワーク | Bootstrap（CDN） |
| データベース | MariaDB |
| DB接続 | SQLAlchemy / PyMySQL |
| バージョン管理 | Git / GitHub |

※ Dockerは使用しません。

---

# 2. 開発参加から環境構築までの流れ

メンバーは以下の順番で作業してください。

1. GitHubアカウントの準備・リポジトリへの参加
2. GitHubからプロジェクトをクローン
3. README.mdを確認
4. README.mdの手順に沿って環境構築
5. 個人用ブランチの作成
6. 開発開始

---

# 3. GitHubとの連携

## 3-1. Gitのインストール

Ubuntuのターミナルを開き、Gitがインストールされているか確認します。

```bash
git --version
```

バージョンが表示されればインストール済みです。

インストールされていない場合は、以下を実行します。

```bash
sudo apt update
sudo apt install git -y
```

## 3-2. GitHubアカウントの準備

GitHubのアカウントを用意してください。

https://github.com/

リポジトリの共同作業者として招待された場合は、GitHubから届く招待を承認してください。

このプロジェクトでは、以下のリポジトリを使用します。

**リポジトリ：**

https://github.com/sinon0215/syuukatu

※ リポジトリを閲覧できることと、変更をpushできることは別です。pushするには共同作業者としての書き込み権限が必要です。

## 3-3. GitHubからプロジェクトを取得する

Ubuntuのターミナルで、プロジェクトを保存したい場所に移動します。

例：

```bash
cd ~
```

次に、以下を実行します。

```bash
git clone https://github.com/sinon0215/syuukatu.git jsmsystem
```

末尾の `jsmsystem` は、ローカルに作成するフォルダ名です。プロジェクトのフォルダに移動します。

```bash
cd ~/jsmsystem
```

GitHubとの接続先を確認します。

```bash
git remote -v
```

以下のように表示されれば、リモートリポジトリが設定されています。

```text
origin  https://github.com/sinon0215/syuukatu.git (fetch)
origin  https://github.com/sinon0215/syuukatu.git (push)
```

## 3-4. README.mdを確認する

プロジェクトのルートディレクトリにあるREADME.mdを開いてください。

```bash
code README.md
```

VS Codeで開けない場合は、VS Codeから `jsmsystem` フォルダを開き、README.mdを選択してください。

以降の環境構築は、このREADMEの手順に沿って進めます。

---

# 4. 開発環境の構築

## 4-1. Ubuntuのバージョン確認

```bash
lsb_release -a
```

Ubuntu 24.04 LTSを使用します。

## 4-2. Pythonのインストール確認

```bash
python3 --version
```

Python 3.12系を使用します。

インストールされていない場合は、以下を実行します。

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

## 4-3. Gitのユーザー情報設定

GitHubで使用する自分の名前とメールアドレスを設定します。

```bash
git config --global user.name "GitHubのユーザー名"
git config --global user.email "GitHubに登録しているメールアドレス"
```

設定内容を確認します。

```bash
git config --global --list
```

## 4-4. 仮想環境の作成

プロジェクトのルートディレクトリで実行します。

```bash
cd ~/jsmsystem
```

仮想環境を作成します。

```bash
python3 -m venv venv
```

仮想環境を有効化します。

```bash
source venv/bin/activate
```

有効化されると、ターミナルの先頭に `(venv)` と表示されます。

## 4-5. 必要なライブラリのインストール

仮想環境を有効化した状態で実行します。

```bash
pip install -r requirements.txt
```

これにより、requirements.txtに記載されたライブラリがインストールされます。

インストール結果を確認します。

```bash
python -m pip show argon2-cffi
```

パッケージ情報が表示されればインストールされています。今回追加した認証処理では、Argon2idによるパスワードハッシュ化に `argon2-cffi` を使用します。

Pythonから実際に読み込めることも確認します。

```bash
python -c "from argon2 import PasswordHasher; print('Argon2 OK')"
```

`Argon2 OK` と表示されれば読み込み確認は成功です。`ModuleNotFoundError: No module named 'argon2'` が表示された場合は、仮想環境が有効か確認したうえで、次を実行してください。

```bash
python -m pip install argon2-cffi
```

依存ライブラリを追加・変更した場合は、原則として `requirements.txt` を更新し、他のメンバーも次のコマンドで同じ環境を再現できるようにしてください。

```bash
python -m pip install -r requirements.txt
```

---

# 5. MariaDBの構築

## 5-1. MariaDBのインストール

```bash
sudo apt update
sudo apt install mariadb-server mariadb-client -y
```

MariaDBを起動します。

```bash
sudo service mariadb start
```

起動状態を確認します。

```bash
sudo service mariadb status
```

## 5-2. データベースの作成

MariaDBに管理者としてログインします。

```bash
sudo mariadb
```

以下のSQLを実行します。

```sql
CREATE DATABASE jsmsystem
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

## 5-3. データベース接続ユーザーの作成

```sql
CREATE USER 'jsmsystem_user'@'localhost'
IDENTIFIED BY '自分で設定するパスワード';
```

データベースへの権限を付与します。

```sql
GRANT ALL PRIVILEGES ON jsmsystem.*
TO 'jsmsystem_user'@'localhost';
```

権限を確認します。

```sql
SHOW GRANTS FOR 'jsmsystem_user'@'localhost';
```

MariaDBからログアウトします。

```sql
EXIT;
```

※ パスワードは各自で設定してください。安易なパスワードは使用せず、他人に共有しないでください。

## 5-4. テーブル・初期データ・ビューの作成

このプロジェクトのDBは、新規に作成した空のデータベースへSQLを順番に実行して構築します。

SQLファイルは次の順番で実行します。

1. sql/tables/：テーブル定義
2. sql/seeds/：開発用の初期データ
3. sql/views/：集計ビュー

プロジェクトのルートディレクトリで、以下を実行してください。

```bash
cd ~/jsmsystem
cat sql/tables/*.sql | mariadb -u jsmsystem_user -p jsmsystem
cat sql/seeds/*.sql | mariadb -u jsmsystem_user -p jsmsystem
mariadb -u jsmsystem_user -p jsmsystem < sql/views/vw_student_follow_up.sql
```

各コマンドでMariaDBユーザーのパスワードを入力します。SQLファイルは番号順に実行されるため、ファイル名の番号は変更しないでください。

これらのSQLは新規作成した空のデータベースに対して一度だけ実行してください。テーブル作成や初期データ投入を同じDBに繰り返すと、重複エラーになります。

**テーブル定義の内容**

- 管理者・学生・教員のロール
- 初回ログイン時のパスワード変更フラグ
- アカウント作成者を記録する created_by_user_id
- ログイン状態をサーバー側で管理する auth_sessions
- 学生の活動履歴・教員の指導記録・選考日程などの各テーブル

これらはすべて sql/tables/ 内の定義に含まれています。

**初期データについて**

sql/seeds/02_users.sql には、ローカル開発用の初期管理者とテストユーザーが登録されています。

| 種別 | ログインID | 初期パスワード |
|---|---|---|
| 管理者 | admin01 | JsmTest123! |
| 教員 | teacher01 | JsmTest123! |
| 学生 | student01 ～ student06 | JsmTest123! |

これらは開発・動作確認専用のアカウントです。本番環境でこの固定アカウントやパスワードを使用しないでください。管理者アカウントは初回ログイン時にパスワード変更が必要です。

## 5-5. データベースへの接続確認

テーブル・初期データ・ビューの作成後、DBへ接続できることを確認します。

```bash
mariadb -u jsmsystem_user -p jsmsystem
```

ログイン後、以下を実行します。

```sql
SELECT DATABASE();
SHOW TABLES;
SELECT COUNT(*) FROM users;
```

SELECT DATABASE() の結果が jsmsystem であり、テーブル一覧とユーザー件数が表示されれば、DBの初期構築は完了です。

```sql
EXIT;
```
---

# 6. 環境変数（.env）の設定

## 6-1. .envファイルの作成

`.env` はプロジェクトのルートディレクトリに作成します。

```text
jsmsystem/
├── .env
├── .gitignore
├── requirements.txt
├── backend/
├── frontend/
└── sql/
```

`.env` の内容は以下のとおりです。

```dotenv
DB_USER=jsmsystem_user
DB_PASSWORD=自分で設定したパスワード
DB_HOST=localhost
DB_PORT=3306
DB_NAME=jsmsystem
```

※ `DB_PASSWORD` はMariaDBのユーザー作成時に設定したパスワードと一致させてください。

## 6-2. .envの管理

`.env` は各自で新規作成し、6-1の設定値を記入してください。

**注意：.envにはパスワードが含まれるため、GitHubにアップロードしないでください。**

`.gitignore` に以下が含まれていることを確認します。

```gitignore
venv/
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.env
.vscode/
.DS_Store
Thumbs.db
```

---

# 7. プロジェクトのディレクトリ構成

```text
jsmsystem/
├── venv/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   ├── connection.py
│   │   │   ├── session.py
│   │   │   └── test_connection.py
│   │   ├── __init__.py
│   │   └── main.py
│   └── tests/
├── frontend/
│   ├── pages/
│   │   └── index.html
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
├── sql/
│   ├── tables/
│   ├── seeds/
│   └── views/
├── .env
├── .gitignore
└── requirements.txt
```

※ 開発の進行に応じてファイルやディレクトリが追加される場合があります。

---

# 8. データベース接続の確認

仮想環境を有効化した状態で、以下を実行します。

```bash
cd ~/jsmsystem
source venv/bin/activate
cd backend
```

データベース接続テストを実行します。

```bash
python -m app.database.test_connection
```

以下のように表示されれば成功です。

```text
DB接続成功: (1,)
```

エラーが発生した場合は、`.env` の設定、MariaDBの起動状態、ユーザー権限を確認してください。

---

# 9. FastAPIの起動・動作確認

## 9-1. FastAPIの起動

プロジェクトのルートディレクトリから実行します。

```bash
cd ~/jsmsystem
source venv/bin/activate
cd backend
uvicorn app.main:app --reload
```

## 9-2. ブラウザで確認

以下のURLにアクセスします。

| URL | 内容 |
|---|---|
| http://127.0.0.1:8000/ | トップページ |
| http://127.0.0.1:8000/api/health | API動作確認 |
| http://127.0.0.1:8000/docs | APIドキュメント |

画面が表示され、APIのヘルスチェックが正常に返ってくれば基本環境の構築は完了です。

`/api/health` はAPIサーバーの稼働確認です。DB接続の確認とは別なので、DBについては8章の接続テストも実行してください。

## 9-3. 認証APIの確認

認証APIはSwagger UIから確認できます。

```text
http://127.0.0.1:8000/docs
```

現在実装されている主な認証APIは次のとおりです。

| メソッド | URL | 内容 |
|---|---|---|
| POST | `/api/auth/login` | ログインしてセッションCookieを発行 |
| GET | `/api/auth/me` | ログイン中のユーザー情報を取得 |
| POST | `/api/auth/logout` | ログアウトしてセッションを無効化 |
| POST | `/api/auth/password` | パスワードを変更 |

ログインにはDBに登録済みの有効なアカウントが必要です。管理者・学生・教員のアカウント情報は、DBの初期データまたは管理者によるアカウント作成で準備してください。初回パスワード変更が必要なアカウントは、パスワード変更が完了するまで通常の認証必須機能を利用できません。

※ APIの実装状況や入力項目は変更される場合があります。Swagger UIに表示される最新の定義を確認してください。

サーバーを停止するときは、ターミナルで `Ctrl + C` を押します。

---

# 10. 個人用ブランチの作成

環境構築が完了したら、開発用の個人ブランチを作成します。

## 10-1. mainブランチの状態を確認

```bash
cd ~/jsmsystem
git switch main
git pull origin main
```

## 10-2. 個人ブランチの作成

以下のコマンドで、自分の名前や担当機能が分かるブランチを作成します。

```bash
git switch -c 自分のブランチ名
```

例：

```bash
git switch -c member-a
```

現在のブランチを確認します。

```bash
git branch
```

`*` が付いているブランチが、現在作業しているブランチです。

**開発作業は必ず自分の個人ブランチで行ってください。**

---

# 11. GitHubへの変更の送信

開発した内容をGitHubに送信するときは、以下の手順で行います。

## 11-1. 変更内容の確認

```bash
git status
```

## 11-2. 変更ファイルの追加

```bash
git add .
```

## 11-3. コミット

```bash
git commit -m "変更内容を記述"
```

例：

```bash
git commit -m "ログイン画面を作成"
```

**コミットメッセージのルール**

- コミットメッセージは、固有名詞・製品名・技術名などを除き、日本語で記述します。
- 変更内容が分かるように「何を追加・修正・削除したか」を簡潔に書きます。
- 英語だけのメッセージや、内容が分からない「update」「fix」だけのメッセージは避けてください。
- ブランチ名やファイル名など、識別のために必要な固有名詞はそのまま使用できます。

例：

```bash
git commit -m "管理者ログイン機能を追加"
git commit -m "DB接続エラーを修正"
git commit -m "学生一覧画面の表示を修正"
```

GitHub上でPull Requestを作成するときのタイトル・説明も、同じ方針で日本語を基本としてください。

## 11-4. GitHubへ送信

個人ブランチを初めて送信するときは、以下を実行します。

```bash
git push -u origin 自分のブランチ名
```

例：

```bash
git push -u origin member-a
```

2回目以降は、以下だけで送信できます。

```bash
git push
```

## 11-5. Pull Requestの作成

GitHubのリポジトリを開き、自分のブランチから `main` ブランチに向けてPull Requestを作成します。

レビュー・確認を受けてからmainへ取り込みます。

**mainブランチへの直接pushは禁止します。**

---

# 12. 次回以降の開発開始手順

2回目以降の開発では、以下の手順で作業を始めます。

```bash
cd ~/jsmsystem
```

```bash
git fetch origin
```

自分のブランチに切り替えます。

```bash
git switch 自分のブランチ名
```

mainの最新変更を自分のブランチに取り込みます。

```bash
git merge origin/main
```

仮想環境を有効化します。

```bash
source venv/bin/activate
```

MariaDBが停止している場合は起動します。

```bash
sudo service mariadb start
```

FastAPIを起動します。

```bash
cd backend
uvicorn app.main:app --reload
```

---

# 13. 開発時のルール

1. mainブランチで直接開発しない。
2. 必ず個人ブランチを作成して作業する。
3. 作業前にGitのブランチと変更状態を確認する。
4. 作業内容ごとにcommitする。
5. GitHubへ送信するときは個人ブランチへpushする。
6. mainへの取り込みはPull Requestを使用する。
7. `.env` やパスワードなどの秘密情報をGitHubにアップロードしない。
8. 不明点やエラーが発生した場合は、自己判断で既存の設定を大きく変更せず、チーム内で確認する。

---

# 14. よく使うコマンド一覧

| コマンド | 内容 |
|---|---|
| `git clone URL` | リポジトリを取得 |
| `git remote -v` | 接続先を確認 |
| `git status` | 変更状態を確認 |
| `git branch` | ブランチを確認 |
| `git switch main` | mainへ切り替え |
| `git switch -c 名前` | 個人ブランチを作成 |
| `git fetch origin` | リモートの情報を取得 |
| `git merge origin/main` | mainの変更を取り込む |
| `git add .` | 変更を追加 |
| `git commit -m "内容"` | 日本語で変更内容を記録 |
| `git push -u origin 名前` | 初回push |
| `git push` | 2回目以降のpush |
| `source venv/bin/activate` | 仮想環境を有効化 |
| `deactivate` | 仮想環境を終了 |
| `sudo service mariadb start` | MariaDBを起動 |
| `uvicorn app.main:app --reload` | FastAPIを起動 |

---

# 15. 環境構築完了の確認

以下がすべて完了していれば、開発を開始できます。

- [ ] GitHubリポジトリをクローンできた
- [ ] README.mdを確認した
- [ ] Ubuntu・Pythonの準備ができた
- [ ] 仮想環境を作成できた
- [ ] requirements.txtのライブラリをインストールできた
- [ ] `argon2-cffi` のインストールと読み込みを確認できた
- [ ] MariaDBを起動できた
- [ ] jsmsystemデータベースを作成できた
- [ ] `.env` を設定できた
- [ ] SQLAlchemyからDBに接続できた
- [ ] sql/tables のテーブルを作成できた
- [ ] sql/seeds の初期データを投入できた
- [ ] sql/views のビューを作成できた
- [ ] FastAPIを起動できた
- [ ] `/api/health` と `/docs` を確認できた
- [ ] 個人用ブランチを作成できた

以上で、就活支援システムの開発環境構築は完了です。

# 16. 仮想環境とサーバー起動一括実行コマンド

cat <<'EOF' >> ~/.bashrc

jsm() {
    cd ~/jsmsystem || return
    source venv/bin/activate
    code .
    cd backend || return
    uvicorn app.main:app --reload
}
EOF

source ~/.bashrc
