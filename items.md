# JSM（Job Support Management）開発仕様書・開発手順書

> 本書は、従来の `items.md` と `命名規則.md` を統合した開発基準である。\
> 命名規則については `命名規則.md`
> の定義を優先し、その他の仕様は変更が必要な箇所を除いて従来の
> `items.md` を引き継ぐ。\
> 本書に記載された構成は標準構成・設計方針を含む。ファイルや機能がすでに実装されていることを意味しない。

------------------------------------------------------------------------

# 1. ドキュメントの目的と基本方針

このドキュメントは、JSM（Job Support
Management）の共通仕様・画面仕様・API仕様・DB仕様・命名規則・開発手順を定義する。

機能ごとに担当者を分けて並行開発するため、担当者ごとに命名規則・APIの受け渡し方法・データ形式・ファイル構成が異なることを防ぐ。全担当者は本書を共通の開発基準として使用する。

## 1-1. 開発の基本方針

1.  機能ごとに担当者を分けて開発する。
2.  フロントエンドとバックエンドのAPI仕様は実装前に決定する。
3.  画面・コンポーネントの命名規則を統一する。
4.  APIのURL・HTTPメソッド・リクエスト・レスポンスを統一する。
5.  DBへのアクセスはバックエンド経由で行う。
6.  DB接続・セッション管理は共通処理を使用する。
7.  共通ファイルは担当者の判断だけで変更しない。
8.  各機能は単体テスト・結合テストを行ってから完了とする。
9.  仕様変更が発生した場合は本書も更新する。
10. 画面全体は画面ごとのHTMLファイルで管理し、JavaScriptによる単一HTML内の画面切り替えを行わない。

## 1-2. 仕様と実装進捗の区別

本書には今後実装する機能の仕様も記載する。仕様が記載されていることを実装完了の意味として扱わない。

  状態         意味
  ------------ --------------------------------
  未着手       実装を開始していない
  実装中       実装作業を進めている
  実装完了     コードの実装が完了している
  テスト完了   単体・結合テストが完了している
  保留         仕様や依存関係の確認が必要

------------------------------------------------------------------------

# 2. 開発環境・技術構成

  分類                技術
  ------------------- --------------------------
  OS                  Ubuntu 24.04 LTS（WSL2）
  エディタ            Visual Studio Code
  バックエンド        Python 3.12
  Webフレームワーク   FastAPI
  APIサーバー         Uvicorn
  フロントエンド      HTML / CSS / JavaScript
  CSSフレームワーク   Bootstrap（CDN）
  データベース        MariaDB
  ORM                 SQLAlchemy
  DBドライバ          PyMySQL
  環境変数            python-dotenv
  バージョン管理      Git / GitHub

## 2-1. 開発時の共通ルール

-   Dockerは使用しない。
-   フロントエンドとバックエンドを分離する。
-   フロントエンドからMariaDBへ直接接続しない。
-   API通信はHTTPとJSONを基本とする。
-   DB接続情報は `.env` で管理する。
-   DB操作はSQLAlchemyを使用する。
-   DBセッションは共通の `get_db()` を使用する。
-   入力値の検証はバックエンドでも必ず実施する。
-   認証・権限確認はフロントエンドだけに依存しない。
-   `.env` などの秘密情報をGitHubへ登録しない。

------------------------------------------------------------------------

# 3. プロジェクトのディレクトリ構成

## 3-1. 現在の基本構成

現在のリポジトリに存在するファイル・ディレクトリを確認する際の基準となる構成。実際の状態は開発開始時にGitHubの対象ブランチで確認する。

``` text
jsmsystem/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   ├── session.py
│   │   │   └── test_connection.py
│   │   └── main.py
│   └── tests/
├── frontend/
│   ├── pages/
│   ├── css/
│   ├── js/
│   └── images/
├── sql/
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── items.md
```

## 3-2. 今後の標準構成

画面単位のHTML分割と、命名規則に基づくコンポーネント管理を反映した標準構成。

``` text
jsmsystem/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── companies.py
│   │   │   ├── applications.py
│   │   │   ├── memos.py
│   │   │   ├── teacher_dashboard.py
│   │   │   └── guidance.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── company_service.py
│   │   │   ├── application_service.py
│   │   │   ├── memo_service.py
│   │   │   └── guidance_service.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   └── session.py
│   │   └── main.py
│   └── tests/
├── frontend/
│   ├── pages/
│   │   ├── login.html
│   │   ├── student-home.html
│   │   ├── teacher-class-select.html
│   │   └── teacher-dashboard.html
│   ├── components/
│   │   ├── layout/
│   │   ├── nav/
│   │   ├── ui/
│   │   ├── tbl/
│   │   ├── mdl/
│   │   └── chart/
│   ├── css/
│   │   ├── common.css
│   │   ├── components.css
│   │   └── pages/
│   │       ├── login.css
│   │       ├── student-home.css
│   │       ├── teacher-class-select.css
│   │       └── teacher-dashboard.css
│   ├── js/
│   │   ├── api.js
│   │   ├── common.js
│   │   ├── components.js
│   │   └── pages/
│   │       ├── login.js
│   │       ├── student-home.js
│   │       ├── teacher-class-select.js
│   │       └── teacher-dashboard.js
│   └── images/
├── sql/
│   ├── tables/
│   ├── views/
│   └── seeds/
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── items.md
```

※
これは今後の標準構成であり、すべてのファイルが現時点で存在するわけではない。新規作成するときは既存構成を確認してから追加する。担当機能に不要なファイルを先行して大量に作成しない。

## 3-3. 画面単位のファイル構成

原則として、1画面につきHTML・CSS・JavaScriptを1セット作成する。

例：学生トップ画面

``` text
frontend/
├── pages/
│   └── student-home.html
├── css/pages/
│   └── student-home.css
└── js/pages/
    └── student-home.js
```

HTML・CSS・JavaScriptは同じ画面名にする。画面固有の処理は画面専用JavaScriptに記述し、共通処理は
`common.js` などにまとめる。API通信の共通処理は `api.js` にまとめる。

------------------------------------------------------------------------

# 4. 命名規則

命名規則は、統合元の `命名規則.md`
を優先する。命名規則.mdに明記されていない対象については、従来の
`items.md` の規則を維持する。

## 4-1. UIコンポーネントのプレフィックス

部品の役割と再利用範囲が一目で分かるように、コンポーネント名の先頭に必ずプレフィックスを付ける。

  --------------------------------------------------------------------------------------------------------
  プレフィックス    意味・役割                   再利用の単位                     命名例
  ----------------- ---------------------------- -------------------------------- ------------------------
  `layout-`         画面全体の枠組み・骨格       アプリ全体で共通                 `layout-auth`,
                                                                                  `layout-app`

  `nav-`            ナビゲーション・メニュー系   ロール（学生・教員）ごとに共通   `nav-sidebar`,
                                                                                  `nav-top-header`

  `ui-`             最小単位の汎用UIパーツ       画面を問わず再利用               `ui-status-badge`,
                                                                                  `ui-kpi-card`,
                                                                                  `ui-search-bar`

  `tbl-`            一覧テーブル（表）パーツ     対象データごとに共通             `tbl-student-apps`,
                                                                                  `tbl-teacher-students`

  `mdl-`            モーダル（ポップアップ）     操作ごとに呼び出し               `mdl-company-add`,
                                                                                  `mdl-memo-edit`

  `chart-`          グラフ描画パーツ             ダッシュボード等で再利用         `chart-offer-ratio`,
                                                                                  `chart-job-dist`
  --------------------------------------------------------------------------------------------------------

## 4-2. 表記ルール

  ---------------------------------------------------------------------------------------
  対象                       命名規則                           例
  -------------------------- ---------------------------------- -------------------------
  HTMLのid・class            ケバブケース                       `ui-search-bar-student`

  コンポーネントファイル名   ケバブケース                       `ui-search-bar.html`

  HTML画面ファイル           ケバブケース                       `student-home.html`

  CSSファイル                ケバブケース                       `student-home.css`

  JavaScriptファイル         ケバブケース                       `student-home.js`

  JavaScript関数・変数       キャメルケース                     `fetchCompanies()`,
                                                                `companyList`

  JavaScript定数             UPPER_SNAKE_CASE                   `API_BASE_URL`

  DBカラム・JSONキー         スネークケース                     `company_name`,
                                                                `next_event_date`

  Pythonファイル             snake_case                         `company_service.py`

  Python関数・変数           snake_case                         `get_company_list()`,
                                                                `company_id`

  Pythonクラス               PascalCase                         `CompanyCreate`

  DBテーブル                 snake_case・複数形                 `companies`

  API URL                    小文字・複数形の名詞を基本とする   `/api/companies`
  ---------------------------------------------------------------------------------------

※
命名規則.mdで明示された「HTMLのid/class・コンポーネントファイル名」「JavaScriptの関数・変数」「DBカラム・JSONキー」の規則を優先する。命名規則.mdで指定されていないCSS・JavaScriptファイル名、Python、DBテーブル、API
URLは従来のitems.mdの規則を維持する。

## 4-3. コンポーネント名のルール

-   すべて小文字とハイフンで記述する。
-   役割が分かる英単語を使用する。
-   同じ用途の部品は同じコンポーネント名を使用する。
-   再利用する部品は共通コンポーネントとして管理する。
-   画面固有の要素は、共通部品と混同しない名前にする。
-   コンポーネントファイル名はコンポーネント名と一致させる。

## 4-4. JavaScriptの関数命名

処理内容に応じて、以下の動詞を使用する。

  接頭語       役割                      例
  ------------ ------------------------- -------------------------
  `fetch`      APIなどからデータを取得   `fetchCompanies()`
  `render`     画面に描画                `renderCompanyList()`
  `open`       モーダルなどを開く        `openCompanyModal()`
  `close`      モーダルなどを閉じる      `closeCompanyModal()`
  `save`       保存処理                  `saveCompany()`
  `create`     新規作成                  `createCompany()`
  `update`     更新処理                  `updateApplication()`
  `delete`     削除処理                  `deleteCompany()`
  `validate`   入力値検証                `validateCompanyForm()`
  `handle`     イベント処理              `handleSubmit()`

``` javascript
async function fetchCompanies() {
    // 企業一覧取得
}

function renderCompanyList(companies) {
    // 企業一覧描画
}

function openCompanyModal() {
    // モーダル表示
}
```

## 4-5. Pythonの命名

Python側はPythonの標準的な命名規則に従う。JavaScriptのcamelCaseをPython側に持ち込まない。

``` python
def get_company_list():
    pass


def create_company():
    pass


class CompanyCreate:
    pass
```

## 4-6. JSON・DBの命名

JSONキーとDBカラムはsnake_caseに統一する。

正しい例：

``` json
{
    "company_id": 1,
    "company_name": "株式会社サンプル",
    "next_event_date": "2026-12-10"
}
```

誤った例：

``` json
{
    "companyId": 1,
    "companyName": "株式会社サンプル"
}
```

JavaScript側でもJSONのキー名は変換せずに使用する。

``` javascript
console.log(company.company_name);
```

## 4-7. HTMLのid・class

HTMLのidとclassにも、該当するコンポーネントのプレフィックスを含むケバブケースを使用する。

``` html
<div class="ui-search-bar" id="ui-search-bar-student">
    ...
</div>
```

同じコンポーネントを複数配置する場合、classは共通名、idは画面内で重複しない名前にする。

``` html
<div class="ui-status-badge" id="ui-status-badge-application-1">
    書類選考
</div>
```

------------------------------------------------------------------------

# 5. コンポーネントの配置・再利用ルール

## 5-1. コンポーネントの配置先

  種類        配置先
  ----------- -------------------------------
  `layout-`   `frontend/components/layout/`
  `nav-`      `frontend/components/nav/`
  `ui-`       `frontend/components/ui/`
  `tbl-`      `frontend/components/tbl/`
  `mdl-`      `frontend/components/mdl/`
  `chart-`    `frontend/components/chart/`

ファイル名もコンポーネント名と一致させる。

``` text
frontend/components/
├── layout/
│   ├── layout-auth.html
│   └── layout-app.html
├── nav/
│   ├── nav-sidebar.html
│   ├── nav-sidebar-menu.html
│   └── nav-top-header.html
├── ui/
│   ├── ui-brand-logo.html
│   ├── ui-search-bar.html
│   ├── ui-status-badge.html
│   ├── ui-kpi-card.html
│   ├── ui-page-header.html
│   └── ui-modal-footer-actions.html
├── tbl/
│   ├── tbl-student-apps.html
│   ├── tbl-teacher-students.html
│   └── tbl-detail-apps.html
├── mdl/
│   ├── mdl-company-add.html
│   ├── mdl-memo-edit.html
│   └── mdl-student-detail.html
└── chart/
    ├── chart-offer-ratio.html
    └── chart-job-dist.html
```

現在のフロントエンドはHTMLを直接配信する構成であり、PHPのincludeは使用しない。コンポーネントをHTMLファイルに分離する場合は、読み込み方法・初期化方法を共通化する。コンポーネント読み込み処理が未実装の段階で、各担当者が独自の読み込み方法を作らない。

## 5-2. モックに基づくコンポーネント一覧

### 共通パーツ

  コンポーネント          用途
  ----------------------- ----------------------
  `nav-sidebar`           左側メニュー全体
  `ui-brand-logo`         JSMロゴ
  `ui-mode-indicator`     学生・教員モード表示
  `nav-sidebar-menu`      サイドバーメニュー
  `ui-status-indicator`   デモデータ表示バッジ
  `nav-top-header`        上部ヘッダー

### 学生マイページ

  コンポーネント          用途
  ----------------------- --------------------------
  `layout-app`            ログイン後の画面枠
  `ui-page-header`        画面タイトル・操作ボタン
  `ui-alert-banner`       直近のスケジュール通知
  `tbl-student-apps`      応募企業・選考状況一覧
  `tbl-row-student-app`   テーブルの各行
  `ui-status-badge`       選考ステータス表示
  `ui-btn-edit`           更新・メモ編集ボタン

### 企業登録モーダル（REQ-01）

  コンポーネント              用途
  --------------------------- --------------------
  `mdl-company-add`           企業登録モーダル
  `ui-input-text`             テキスト入力
  `ui-select-status`          選考ステータス選択
  `ui-input-date`             日付入力
  `ui-modal-footer-actions`   モーダル操作ボタン

### 選考メモ・振り返り（REQ-02）

  コンポーネント              用途
  --------------------------- ----------------------
  `mdl-memo-edit`             選考メモ編集モーダル
  `ui-select-status`          選考ステータス選択
  `ui-input-date`             次回選考日
  `ui-textarea-memo`          選考メモ入力
  `ui-ai-advice-box`          AIアドバイス表示
  `ui-modal-footer-actions`   保存・閉じるボタン

### 教員ダッシュボード（REQ-03）

  コンポーネント           用途
  ------------------------ ------------------------
  `ui-page-header`         画面見出し
  `ui-kpi-card`            人数・内定率などの数値
  `chart-offer-ratio`      クラス内定状況グラフ
  `chart-job-dist`         志望職種別分布グラフ
  `ui-filter-tabs`         クイック絞り込み
  `ui-search-bar`          検索・絞り込み
  `tbl-teacher-students`   クラス学生一覧
  `ui-alert-badge`         要フォローバッジ
  `ui-btn-detail`          学生詳細ボタン

### 学生詳細・指導記録（REQ-04）

  コンポーネント           用途
  ------------------------ --------------------
  `mdl-student-detail`     学生詳細モーダル
  `tbl-detail-apps`        学生の応募企業一覧
  `ui-status-badge`        選考状況
  `ui-inline-memo-form`    教員指導メモ入力
  `ui-memo-history-list`   指導履歴一覧
  `ui-class-card`          クラス選択カード
  `ui-search-bar`          学生検索
  `ui-btn-delete`          登録企業削除ボタン

## 5-3. 再利用ルール

以下は複数画面で共通利用する。

-   `ui-brand-logo`
-   `ui-search-bar`
-   `ui-status-badge`
-   `ui-kpi-card`
-   `ui-modal-footer-actions`
-   `ui-page-header`
-   `nav-sidebar`
-   `nav-top-header`

同じ見た目・同じ役割の部品を画面ごとに複製しない。表示内容やサイズが異なる場合は、共通コンポーネントの引数・属性・修飾クラスで対応する。

------------------------------------------------------------------------

# 6. 画面構成・画面遷移

## 6-1. 画面ごとにHTMLファイルを分ける

現在のフロントモックでは、単一のHTMLファイル内にログイン画面・学生画面・教員画面を配置し、JavaScriptで表示を切り替えている。今後の実装ではこの方式を使用せず、画面ごとにHTMLファイルを作成する。

画面全体の切り替えはHTMLページ間の遷移で行う。JavaScriptは各ページ内のデータ取得・描画・検索・絞り込み・モーダル表示などを担当する。

## 6-2. 基本画面一覧

  --------------------------------------------------------------------------------------------
  画面                    HTMLファイル                  役割
  ----------------------- ----------------------------- --------------------------------------
  ログイン画面            `login.html`                  学生・教員のログイン

  学生側トップ画面        `student-home.html`           応募企業・選考状況・予定の確認と管理

  教師側クラス選択画面    `teacher-class-select.html`   教員が担当クラスを選択

  教師側トップ画面        `teacher-dashboard.html`      クラスの就活状況・学生一覧の確認
  --------------------------------------------------------------------------------------------

画面が独立したURL・表示単位として必要になった場合は、同じ規則でHTMLを追加する。たとえば、企業一覧や学生詳細を独立画面にする仕様が決まった場合は
`company-list.html`、`student-detail.html` とする。

## 6-3. 画面遷移

``` text
login.html
  ├── ロールが student
  │      └── student-home.html
  │
  └── ロールが teacher
         └── teacher-class-select.html
                  └── teacher-dashboard.html
```

-   ログイン成功後、サーバーから取得したロールに応じて遷移先を決定する。
-   学生は `student-home.html` を表示する。
-   教員は `teacher-class-select.html` で担当クラスを選択し、その後
    `teacher-dashboard.html` を表示する。
-   URLを直接入力された場合も、バックエンド側でログイン状態・ロール・担当範囲を確認する。
-   ログアウト後はログイン画面へ戻す。
-   画面遷移先をフロントエンドだけで制限して、認可が完了したと判断してはならない。

## 6-4. モーダルと画面の区別

モーダルは独立した画面ではなく、呼び出し元の画面上で操作する部品として扱う。以下は原則としてモーダルのまま管理する。

-   企業登録：`mdl-company-add`
-   選考メモ編集：`mdl-memo-edit`
-   学生詳細・指導記録：`mdl-student-detail`
-   削除確認：`mdl-delete-confirm`

ただし、今後の仕様で独立したURLや画面遷移が必要になった場合は、モーダルではなく画面ファイルを作成する。

## 6-5. 画面専用ファイルのルール

-   HTML・CSS・JavaScriptは同じ画面名にする。
-   画面固有の処理は画面専用JavaScriptに記述する。
-   共通処理は `common.js` または専用の共通ファイルにまとめる。
-   API通信の共通処理は `api.js` にまとめる。
-   画面ごとに独自のAPI通信ルールを作らない。
-   共通CSSと画面専用CSSを分離する。

HTMLからの読み込み例：

``` html
<link rel="stylesheet" href="/css/common.css">
<link rel="stylesheet" href="/css/pages/student-home.css">

<script src="/js/api.js" defer></script>
<script src="/js/common.js" defer></script>
<script src="/js/pages/student-home.js" defer></script>
```

※ 実際のURLはFastAPIの静的ファイル配信設定に合わせる。

------------------------------------------------------------------------

# 7. API共通設計

フロントエンドとバックエンドの接続エラーを防ぐため、API仕様を統一する。APIの仕様は実装前に決定し、フロントエンド担当者とバックエンド担当者が同じ仕様書を使用する。

## 7-1. API URL

APIのURLは `/api/リソース名`
の形式とする。リソース名は複数形の英単語を基本とする。

  機能                 API URL
  -------------------- --------------------------
  認証                 `/api/auth`
  企業                 `/api/companies`
  応募・選考           `/api/applications`
  選考メモ             `/api/memos`
  学生                 `/api/students`
  教員ダッシュボード   `/api/teacher/dashboard`
  指導記録             `/api/guidance-records`
  クラス               `/api/classes`

## 7-2. HTTPメソッド

  メソッド   用途
  ---------- --------------------
  GET        データ取得
  POST       新規登録・処理実行
  PUT        データ全体の更新
  PATCH      データの一部更新
  DELETE     データ削除

例：

``` text
GET    /api/companies
GET    /api/companies/1
POST   /api/companies
PATCH  /api/companies/1
DELETE /api/companies/1
```

URLに `get` や `create` などの処理名を付けない。

## 7-3. パラメータの受け取り方

  受け取り方法      使用場面                     例
  ----------------- ---------------------------- --------------------
  Path Parameter    対象IDの指定                 `/api/companies/1`
  Query Parameter   検索・絞り込み・ページング   `?keyword=IT`
  JSON Body         登録・更新                   企業情報
  Form Data         ファイルアップロード         画像・添付ファイル

Path Parameter例：

``` python
@router.get("/{company_id}")
def get_company(company_id: int):
    ...
```

Query Parameter例：

``` python
@router.get("")
def get_companies(
    keyword: str | None = None,
    limit: int = 20
):
    ...
```

JSON Body例：

``` json
{
    "company_name": "株式会社サンプル",
    "industry": "IT",
    "job_type": "システムエンジニア"
}
```

Pydantic Schema例：

``` python
from pydantic import BaseModel


class CompanyCreate(BaseModel):
    company_name: str
    industry: str | None = None
    job_type: str | None = None
```

JSON Bodyの項目名とPydantic Schemaの項目名は完全に一致させる。

## 7-4. API共通レスポンス形式

すべてのAPIは、原則として以下の形式でレスポンスを返す。

成功時：

``` json
{
    "success": true,
    "message": "企業情報を取得しました。",
    "data": {
        "id": 1,
        "company_name": "株式会社サンプル",
        "industry": "IT"
    }
}
```

失敗時：

``` json
{
    "success": false,
    "message": "企業情報の取得に失敗しました。",
    "data": null
}
```

  キー        型                      内容
  ----------- ----------------------- ----------------
  `success`   boolean                 成功・失敗
  `message`   string                  処理結果の説明
  `data`      object / array / null   実際のデータ

-   成功時は `success: true`。
-   失敗時は `success: false`。
-   一覧データは `data` の中に配列として格納する。
-   データがない場合は空配列 `[]` または `null` を仕様に従って使用する。
-   APIごとに独自のトップレベル構造を作らない。
-   FastAPIのバリデーションエラーも、可能な限り共通レスポンス形式に統一する。

## 7-5. HTTPステータスコード

  コード   内容
  -------- ----------------------
  200      取得・更新・削除成功
  201      新規登録成功
  400      リクエスト不正
  401      未認証
  403      権限不足
  404      対象データなし
  409      重複・競合
  422      入力値検証エラー
  500      サーバー内部エラー

共通レスポンス本文を返す場合は、原則として200または201を使用する。204を使用する場合は本文を返さないため、フロントエンド側でJSONを解析しない。特別な理由がなければ、削除APIも200で共通レスポンスを返す。

## 7-6. 日付・数値・NULLの形式

  データ       形式           例
  ------------ -------------- -----------------------------
  日付         `YYYY-MM-DD`   `2026-12-10`
  日時         ISO 8601       `2026-12-10T10:30:00+09:00`
  ID           integer        `1`
  金額・割合   number         `75.5`
  真偽値       boolean        `true`
  未設定       null           `null`

日付を曖昧な文字列として扱わず、API仕様書でデータ型を明記する。

------------------------------------------------------------------------

# 8. フロントエンドのAPI通信ルール

## 8-1. 共通API通信ファイル

API通信は `frontend/js/api.js` にまとめる。画面ごとに `fetch()`
のエラー処理やレスポンス解析を独自実装しない。

## 8-2. API通信の共通処理例

``` javascript
const API_BASE_URL = "/api";

async function apiRequest(url, options = {}) {
    const response = await fetch(`${API_BASE_URL}${url}`, {
        credentials: "same-origin",
        ...options
    });

    const result = await response.json();

    if (!response.ok || !result.success) {
        throw new Error(
            result.message || "API通信に失敗しました。"
        );
    }

    return result.data;
}

async function apiGet(url) {
    return apiRequest(url, {
        method: "GET",
        headers: {
            "Accept": "application/json"
        }
    });
}

async function apiPost(url, data) {
    return apiRequest(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        body: JSON.stringify(data)
    });
}

async function apiPatch(url, data) {
    return apiRequest(url, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        body: JSON.stringify(data)
    });
}

async function apiDelete(url) {
    return apiRequest(url, {
        method: "DELETE",
        headers: {
            "Accept": "application/json"
        }
    });
}
```

※
上記は共通処理の設計例。実装時にFastAPIのエラー形式・認証方式・本文なしレスポンスへの対応を確認して確定する。

## 8-3. API利用例

``` javascript
async function fetchCompanies() {
    try {
        const companies = await apiGet("/companies");
        renderCompanyList(companies);
    } catch (error) {
        console.error("企業一覧取得エラー:", error);
        showErrorMessage(error.message);
    }
}
```

## 8-4. API通信時の注意事項

-   API URLは `/api/` から始める。
-   JSONを送るときは `Content-Type: application/json` を指定する。
-   JSONを受け取るときは `Accept: application/json` を指定する。
-   Cookieセッション認証を採用する場合は `credentials: "same-origin"`
    を基本とする。
-   `response.ok` と `success` の両方を確認する。
-   通信中はボタンを無効化し、二重送信を防ぐ。
-   エラーは画面上で分かりやすく表示する。
-   APIから取得した文字列をHTMLとして直接挿入しない。
-   API通信は共通処理を利用する。
-   204レスポンスなど本文がない場合はJSON解析を行わない。

------------------------------------------------------------------------

# 9. バックエンドの共通設計

バックエンドは以下の役割分担を守る。

## 9-1. Router

配置先：`backend/app/routers/`

役割： - API URL・HTTPメソッドを定義する。 - リクエストを受け取る。 -
Schemaによる入力データを受け取る。 - Serviceを呼び出す。 -
HTTPステータスと共通レスポンスを返す。 -
認証・権限チェックを適切な共通処理と連携させる。

Routerに複雑なDB操作や業務ロジックを直接記述しない。

## 9-2. Service

配置先：`backend/app/services/`

役割： - 業務ロジックを実装する。 - DBから取得したデータを処理する。 -
登録・更新・削除などの処理を行う。 -
複数テーブルにまたがる処理をまとめる。

## 9-3. Model

配置先：`backend/app/models/`

役割： - SQLAlchemyによるDBテーブル定義を管理する。 -
カラム・型・主キー・外部キー・リレーションを定義する。 - DB構造は `sql/`
内のテーブル定義を正とする。

## 9-4. Schema

配置先：`backend/app/schemas/`

役割： - APIのリクエスト項目を定義する。 -
APIのレスポンス項目を定義する。 - Pydanticによる入力値検証を行う。 - DB
ModelとAPI入出力を分離する。

## 9-5. Database

配置先：`backend/app/database/`

-   `connection.py`：DBエンジン・Baseなど接続の基礎を管理する。
-   `session.py`：DBセッション取得処理を管理する。
-   各Router・Serviceで独自のDB接続を作成しない。
-   DBセッションは共通の `get_db()` を使用する。

------------------------------------------------------------------------

# 10. データベース設計・運用ルール

## 10-1. DB構造の参照元

DB構造を確認・変更するときは、GitHubリポジトリの `sql/`
フォルダを参照元とする。実際のテーブル・カラム・型・制約はSQL定義を確認してから実装する。

標準的な配置：

``` text
sql/
├── tables/
├── views/
└── seeds/
```

-   `sql/tables/`：テーブル定義
-   `sql/views/`：ビュー定義
-   `sql/seeds/`：初期データ

`items.md`
内のAPI候補や画面案にテーブル名が書かれていても、SQL定義に存在しないテーブルを既存テーブルとして扱わない。DBのID型・外部キー・NULL可否・ユニーク制約などはSQLを確認する。

## 10-2. DB設計ルール

-   既存テーブルで管理できる情報を重複して別テーブルに保存しない。
-   主キー・外部キー・ユニーク制約を確認する。
-   DBカラム名はsnake_caseに統一する。
-   テーブル名はsnake_caseの複数形を基本とする。
-   日付・日時・数値の型を用途に合わせる。
-   NULLを許可するかどうかを仕様として決める。
-   DB構造を変更する場合は、関連するAPI・Model・Schema・画面への影響を確認する。
-   SQL定義とSQLAlchemy Modelの内容を一致させる。

## 10-3. 現在のDBテーブル群

現在の `sql/tables/` にあるテーブル定義を基準とする。

1.  `classes`
2.  `users`
3.  `teacher_classes`
4.  `companies`
5.  `applications`
6.  `selection_events`
7.  `selection_memos`
8.  `guidance_records`
9.  `student_activity_logs`

ビュー：

-   `vw_student_follow_up`

※
テーブルの詳細なカラム・型・制約は必ず該当するSQLファイルを確認する。本一覧はテーブルの存在を示すものであり、カラム仕様の代わりにはならない。

## 10-4. SQLファイルの管理

-   テーブル定義は `sql/tables/` に配置する。
-   ビュー定義は `sql/views/` に配置する。
-   初期データは `sql/seeds/` に配置する。
-   SQLを変更した場合は、Model・Service・Schema・APIとの整合性を確認する。
-   本番・共有環境のDBを変更する前に、変更内容と影響範囲を確認する。

------------------------------------------------------------------------

# 11. 認証・権限管理

## 11-1. 認証API候補

  メソッド   URL                    用途
  ---------- ---------------------- ----------------------
  POST       `/api/auth/login`      ログイン
  POST       `/api/auth/logout`     ログアウト
  GET        `/api/auth/me`         ログインユーザー情報
  POST       `/api/auth/password`   パスワード変更

## 11-2. 認証ルール

-   学生・教員のロールをサーバー側で判定する。
-   ロールの値やアカウント状態はDB定義を正とする。
-   初回ログイン時はパスワード変更を要求する仕様とする。
-   パスワードを平文で保存しない。安全なパスワードハッシュを使用する。
-   認証失敗時に内部情報やパスワードの存在を推測できる詳細を表示しない。
-   ログアウト時はサーバー側の認証状態も無効化する。
-   教員は担当クラスの学生情報だけを参照できるようにする。
-   学生は自分自身の応募・選考情報だけを操作できるようにする。
-   URLを直接入力しても、サーバー側の認可を通過しなければデータを取得できないようにする。

## 11-3. DBとの対応

ユーザー情報・ロールなどは `sql/tables/02_users.sql`
を確認する。教員と担当クラスの関係は `sql/tables/03_teacher_classes.sql`
を確認する。テーブル構造を推測して認証処理を実装しない。

------------------------------------------------------------------------

# 12. 機能別仕様・API候補

以下は機能の責務とAPI候補を示す。最終的なURL・リクエスト・レスポンス・権限は、実装前に担当者間で確定する。

## REQ-01：企業登録・応募管理

目的： - 学生が応募企業を登録する。 -
企業名・職種・選考状況・次回選考日などを管理する。 -
登録した情報を学生トップ画面に表示する。

主なUI： - `tbl-student-apps` - `mdl-company-add` - `ui-input-text` -
`ui-select-status` - `ui-input-date` - `ui-modal-footer-actions`

API候補：

  メソッド   URL                                    用途
  ---------- -------------------------------------- --------------
  GET        `/api/companies`                       企業情報取得
  POST       `/api/companies`                       企業登録
  GET        `/api/applications`                    応募一覧取得
  POST       `/api/applications`                    応募登録
  PATCH      `/api/applications/{application_id}`   応募情報更新
  DELETE     `/api/applications/{application_id}`   応募情報削除

## REQ-02：選考メモ・振り返り

目的： - 学生が選考ステータス・次回選考日・振り返りメモを更新する。 -
必要に応じて教員からの指導メモを閲覧する。 -
AIアドバイス機能は別途仕様を確定して連携する。

主なUI： - `mdl-memo-edit` - `ui-select-status` - `ui-input-date` -
`ui-textarea-memo` - `ui-ai-advice-box` - `ui-modal-footer-actions`

API候補：

  ------------------------------------------------------------------------------------------------------
  メソッド                URL                                                    用途
  ----------------------- ------------------------------------------------------ -----------------------
  GET                     `/api/applications/{application_id}/memos`             メモ取得

  POST                    `/api/applications/{application_id}/memos`             メモ登録

  PATCH                   `/api/applications/{application_id}/memos/{memo_id}`   メモ更新
  ------------------------------------------------------------------------------------------------------

## REQ-03：教員ダッシュボード

目的： - 教員が担当クラスの就職活動状況を確認する。 -
クラスの人数・内定者数・内定率・要フォロー人数を表示する。 -
学生一覧を検索・絞り込み・並び替えする。

主なUI： - `ui-page-header` - `ui-kpi-card` - `chart-offer-ratio` -
`chart-job-dist` - `ui-filter-tabs` - `ui-search-bar` -
`tbl-teacher-students` - `ui-alert-badge` - `ui-btn-detail`

API候補：

  ---------------------------------------------------------------------------------------------
  メソッド                URL                                          用途
  ----------------------- -------------------------------------------- ------------------------
  GET                     `/api/teacher/dashboard?class_id=...`        ダッシュボード情報取得

  GET                     `/api/teacher/classes/{class_id}/students`   クラス学生一覧取得
  ---------------------------------------------------------------------------------------------

## REQ-04：学生詳細・指導記録

目的： - 教員が学生の応募企業・選考状況を確認する。 -
企業ごとの指導メモを登録・更新する。 -
学生全体への面談・指導履歴を時系列で管理する。

主なUI： - `mdl-student-detail` - `tbl-detail-apps` -
`ui-inline-memo-form` - `ui-memo-history-list` - `ui-btn-detail`

API候補：

  ------------------------------------------------------------------------------------------------------
  メソッド                URL                                                    用途
  ----------------------- ------------------------------------------------------ -----------------------
  GET                     `/api/teacher/students/{student_id}`                   学生詳細取得

  GET                     `/api/teacher/students/{student_id}/memos`             指導記録取得

  POST                    `/api/teacher/students/{student_id}/memos`             指導記録登録

  PATCH                   `/api/teacher/students/{student_id}/memos/{memo_id}`   指導記録更新
  ------------------------------------------------------------------------------------------------------

## 認証機能

主なUI： - `layout-auth` - `ui-brand-logo` - `ui-class-card`

API候補：

  メソッド   URL                    用途
  ---------- ---------------------- ----------------------
  POST       `/api/auth/login`      ログイン
  POST       `/api/auth/logout`     ログアウト
  GET        `/api/auth/me`         ログインユーザー情報
  POST       `/api/auth/password`   パスワード変更

注意事項： - 学生・教員のロールをサーバー側で判定する。 -
初回ログイン時はパスワード変更を要求する。 -
仮パスワードを平文で保存しない。 - 認証失敗時に内部情報を表示しない。

------------------------------------------------------------------------

# 13. 画面・API・DBの対応関係

機能を実装するときは、画面・API・DBの関係を明確にする。

  -------------------------------------------------------------------------------------
  機能              画面                   API                       DB候補
  ----------------- ---------------------- ------------------------- ------------------
  REQ-01            `student-home`         companies / applications  companies /
                                                                     applications

  REQ-02            `student-home` 内の    applications/{id}/memos   selection_memos
                    `mdl-memo-edit`                                  

  REQ-03            `teacher-dashboard`    teacher/dashboard         classes / users /
                                                                     applications

  REQ-04            `teacher-dashboard`    teacher/students /        guidance_records
                    内の                   guidance-records          
                    `mdl-student-detail`                             

  認証              `login`                auth                      users
  -------------------------------------------------------------------------------------

※ 上記のDB候補は関連を示すためのものであり、実際の結合条件・カラムは
`sql/`
を参照する。画面名は独立HTMLファイル名から拡張子を除いた名称で表す。

同じ情報を複数のテーブルに重複保存しない。APIのレスポンスに含める情報は、画面で必要な項目に限定する。

------------------------------------------------------------------------

# 14. 機能別担当者の作業範囲

## 14-1. 担当者の作業

1.  担当機能の仕様確認
2.  モックの画面要素確認
3.  画面ファイル・コンポーネント名確認
4.  API仕様決定
5.  DB関連確認
6.  バックエンド実装
7.  API単体テスト
8.  フロントエンド実装
9.  API接続
10. 結合テスト
11. Pull Request作成

## 14-2. 変更してよいファイル

原則として担当機能のファイルを変更する。

例：企業管理担当

``` text
backend/app/
├── routers/companies.py
├── services/company_service.py
├── models/company.py
└── schemas/company.py

frontend/
├── pages/student-home.html
├── components/mdl/mdl-company-add.html
├── css/pages/student-home.css
└── js/pages/student-home.js
```

複数機能で共有する画面やファイルを変更する場合は、関係する担当者と事前に調整する。

## 14-3. 共通管理するファイル

以下は複数機能に影響するため、変更前にチーム内で確認する。

  ファイル                               理由
  -------------------------------------- ----------------------------
  `backend/app/main.py`                  Router・静的ファイル登録
  `backend/app/database/connection.py`   DB接続
  `backend/app/database/session.py`      DBセッション
  `frontend/js/api.js`                   全画面のAPI通信
  `frontend/js/common.js`                全画面共通処理
  `frontend/js/components.js`            共通コンポーネント処理
  `frontend/css/common.css`              共通デザイン
  `frontend/css/components.css`          共通コンポーネントデザイン
  `requirements.txt`                     ライブラリ
  `.env.example`                         環境変数
  `sql/` 内の共通テーブル定義            DB構造
  `items.md`                             全体共通仕様

共通ファイルの変更が必要な場合は、変更理由・影響範囲・修正内容を共有してから実施する。

------------------------------------------------------------------------

# 15. 機能開発の標準手順

すべての機能は以下の順番で開発する。

## STEP 1：仕様確認

-   画面の目的を確認する。
-   モックにある表示要素を確認する。
-   必要な操作を整理する。
-   画面ファイル名・コンポーネント名を確認する。
-   他機能との関連を確認する。
-   画面全体を独立HTMLにするか、モーダル・共通コンポーネントとして扱うかを確認する。

## STEP 2：API仕様決定

フロントエンド担当者とバックエンド担当者で以下を決める。

-   API URL
-   HTTPメソッド
-   Path・Queryパラメータ
-   Request Body
-   Response
-   HTTPステータス
-   エラー形式
-   認証・権限

API仕様が決まる前に、フロントとバックを別々に実装しない。

## STEP 3：DB設計

-   `sql/` 内の既存テーブルを確認する。
-   必要なテーブル・カラムを確認する。
-   カラム名・データ型を確認する。
-   主キー・外部キーを確認する。
-   他機能との関連を確認する。
-   既存テーブルとの重複を防ぐ。
-   DB変更が必要な場合はチーム内で合意する。

## STEP 4：バックエンド実装

以下の順番で実装する。

1.  Model
2.  Schema
3.  Service
4.  Router
5.  `main.py` への登録

`main.py` への登録は共通管理者が行うことを基本とする。

## STEP 5：API単体テスト

Swagger UIでAPIを確認する。

``` text
http://127.0.0.1:8000/docs
```

確認する項目：

-   正常なデータ取得
-   正常な登録・更新・削除
-   必須項目がない場合
-   データ型が違う場合
-   存在しないIDを指定した場合
-   未認証の場合
-   権限がない場合
-   DB接続エラーの場合

## STEP 6：フロントエンド実装

以下の順番で実装する。

1.  HTML
2.  CSS
3.  JavaScript
4.  共通コンポーネントの利用

-   画面ごとにHTMLファイルを作成する。
-   HTML・CSS・JavaScriptの画面名を一致させる。
-   モックのコンポーネント名を使用する。
-   共通部品を再利用する。
-   画面全体をJavaScriptで表示・非表示にして切り替えない。

## STEP 7：API接続

-   API URLを確認する。
-   HTTPメソッドを確認する。
-   JSONのキー名を確認する。
-   データ型を確認する。
-   レスポンス形式を確認する。
-   エラー時の表示を確認する。

## STEP 8：結合テスト

-   画面から登録してDBに保存されることを確認する。
-   DBの情報が画面に表示されることを確認する。
-   更新内容が正しく反映されることを確認する。
-   削除後に一覧から消えることを確認する。
-   ロールに応じた画面遷移ができることを確認する。
-   URLを直接入力した場合も認証・権限が守られることを確認する。
-   他機能に影響がないことを確認する。

## STEP 9：Pull Request

-   変更ファイルを確認する。
-   不要な変更がないか確認する。
-   `.env` などの秘密情報が含まれていないか確認する。
-   Pull Requestを作成する。
-   レビューを受けてからmainに取り込む。

------------------------------------------------------------------------

# 16. フロントエンド・バックエンドの接続確認項目

機能を完了とする前に、以下を確認する。

-   [ ] API URLが一致している
-   [ ] HTTPメソッドが一致している
-   [ ] Path Parameterが一致している
-   [ ] Query Parameterが一致している
-   [ ] JSONのキー名が一致している
-   [ ] JSONのデータ型が一致している
-   [ ] 必須・任意項目が一致している
-   [ ] Content-Typeが一致している
-   [ ] レスポンスのキー名が一致している
-   [ ] `success` の判定ができている
-   [ ] `data` の構造が一致している
-   [ ] HTTPステータスコードが正しい
-   [ ] エラー時の表示ができている
-   [ ] 認証・権限が正しく機能する
-   [ ] DBの登録・取得・更新・削除が正常に動作する
-   [ ] 二重送信を防止できている

## 16-1. ブラウザでの確認

開発者ツールの以下を確認する。

  タブ               確認内容
  ------------------ -------------------------------
  Console            JavaScriptエラー
  Network            API URL・メソッド・ステータス
  Network Request    送信したJSON
  Network Response   返却されたJSON

バックエンド側ではUvicornのターミナルログを確認する。

------------------------------------------------------------------------

# 17. GitHub運用ルール

## 17-1. ブランチ

mainブランチに直接開発内容をpushしない。機能ごとに作業ブランチを作成する。

例：

``` text
main
├── feature/auth
├── feature/company
├── feature/application
├── feature/memo
├── feature/teacher-dashboard
└── feature/guidance
```

## 17-2. 開発開始時

``` bash
git fetch origin
git switch 自分のブランチ名
git merge origin/main
```

## 17-3. 変更の保存

``` bash
git status
git add .
git commit -m "変更内容"
```

## 17-4. GitHubへの送信

初回：

``` bash
git push -u origin 自分のブランチ名
```

2回目以降：

``` bash
git push
```

## 17-5. Pull Request

-   作業ブランチからmainに向けて作成する。
-   変更内容を説明する。
-   影響する画面・API・DBを記載する。
-   共通ファイルの変更がある場合は明記する。
-   レビュー後にmainへ取り込む。

------------------------------------------------------------------------

# 18. 機能完了条件

各機能は、画面が表示できるだけでは完了としない。以下をすべて満たした場合に完了とする。

-   [ ] 仕様が確定している
-   [ ] モックの表示要素と一致している
-   [ ] 画面ごとにHTMLファイルが分かれている
-   [ ] コンポーネント命名規則に従っている
-   [ ] API仕様が共有されている
-   [ ] DBとの整合性が取れている
-   [ ] Model・Schema・Service・Routerが分離されている
-   [ ] HTML・CSS・JavaScriptの命名規則に従っている
-   [ ] API通信が正常に行われる
-   [ ] DBへの登録・取得・更新・削除が正常に動作する
-   [ ] 入力エラー・通信エラーに対応している
-   [ ] 認証・権限の確認ができている
-   [ ] ブラウザConsoleに重大なエラーがない
-   [ ] 他機能への影響を確認している
-   [ ] Pull Requestを作成している

------------------------------------------------------------------------

# 19. 共通仕様の変更ルール

以下の変更は複数機能に影響するため、チーム内で合意を取る。

-   コンポーネント命名規則
-   共通コンポーネント
-   API共通レスポンス形式
-   JSONキー命名規則
-   DB接続方法
-   認証・権限管理
-   共通CSS・JavaScript
-   ディレクトリ構成
-   テーブル構造
-   画面分割・画面遷移

変更が決まった場合は `items.md` を更新し、全担当者へ共有する。

------------------------------------------------------------------------

# 20. 最重要ルール

1.  機能ごとに担当を分けても、共通ルールは全員で統一する。
2.  命名規則は本書の第4章を正とし、コンポーネント名には必ず適切なプレフィックスを付ける。
3.  JavaScriptはcamelCase、Python・DB・JSONはsnake_caseに統一する。
4.  API仕様は実装前にフロント・バック双方で決める。
5.  JSONのキー名・データ型を勝手に変更しない。
6.  API共通レスポンス形式を守る。
7.  DB接続処理を機能ごとに独自作成しない。
8.  共通ファイルを変更するときは事前に相談する。
9.  API単体テストを行ってからフロントエンドと接続する。
10. mainブランチへ直接pushしない。
11. 機能単位で動作確認してからPull Requestを作成する。
12. 仕様変更が発生した場合は `items.md` も更新する。
13. 画面ごとにHTMLファイルを作成し、JavaScriptで複数画面を一つのHTML内に切り替え表示しない。
14. DB構造は必ず `sql/` の定義を確認してから実装する。
