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
│   │   ├── password-change.html
│   │   ├── admin-users.html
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
│   │       ├── password-change.css
│   │       ├── admin-users.css
│   │       ├── student-home.css
│   │       ├── teacher-class-select.css
│   │       └── teacher-dashboard.css
│   ├── js/
│   │   ├── api.js
│   │   ├── common.js
│   │   ├── components.js
│   │   └── pages/
│   │       ├── login.js
│   │       ├── password-change.js
│   │       ├── admin-users.js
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

  --------------------------------------------------------------------------------------------------------
  画面                    HTMLファイル                  利用ロール       役割
  ----------------------- ----------------------------- ---------------- --------------------------------------
  ログイン画面            `login.html`                  全ロール         管理者・教員・生徒のログイン

  パスワード変更画面      `password-change.html`        全ロール         初回ログイン時などのパスワード変更

  管理者アカウント管理    `admin-users.html`            管理者           教員・生徒アカウントの作成・管理

  生徒ホーム画面          `student-home.html`           生徒             企業・応募・選考・メモ・予定の管理

  教員クラス選択画面      `teacher-class-select.html`   教員             担当クラスの選択

  教員ダッシュボード      `teacher-dashboard.html`      教員             クラス進捗・要フォロー・予定・学生詳細の確認
  --------------------------------------------------------------------------------------------------------

独立したHTML画面は上記6画面とする。企業登録・選考メモ編集・生徒詳細・削除確認は、呼び出し元画面内のモーダルとして実装する。

## 6-3. 画面遷移

``` text
login.html
  ├── 初回ログイン・パスワード変更が必要
  │      └── password-change.html
  │              └── ロール別の遷移先
  │
  ├── ロールが administrator
  │      └── admin-users.html
  │
  ├── ロールが student
  │      └── student-home.html
  │
  └── ロールが teacher
         └── teacher-class-select.html
                  └── teacher-dashboard.html
```

-   ログイン成功後、サーバーから取得したロールに応じて遷移先を決定する。
-   初回ログイン時など、パスワード変更が必要な場合は先に `password-change.html` を表示する。
-   管理者は `admin-users.html` で教員・生徒のアカウントを管理する。教員・生徒は管理者から配布されたアカウントでログインし、自分で新規登録しない。
-   学生は `student-home.html` を表示する。
-   教員は `teacher-class-select.html` で担当クラスを選択し、その後 `teacher-dashboard.html` を表示する。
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


## 6-6. 画面別仕様・担当範囲

本節は実装担当者が画面単位で作業できるように、各画面の目的・機能・表示項目・操作・権限・ファイル・関連機能を定義する。仕様に記載された機能は実装対象であり、実装済みを意味しない。

### 6-6-1. ログイン画面

**画面名：** ログイン画面  
**HTML：** `frontend/pages/login.html`  
**CSS：** `frontend/css/pages/login.css`  
**JavaScript：** `frontend/js/pages/login.js`  
**利用ロール：** administrator / teacher / student  
**担当：** 担当者A（認証画面担当）

**目的：**
管理者から配布されたログインID・初期パスワードを使用して、利用者がJSMにログインする。利用者自身による公開新規登録は提供しない。

**表示項目：**
- JSMロゴ・システム名
- ログインID入力欄
- パスワード入力欄
- パスワード表示・非表示切り替え
- ログインボタン
- 入力エラー・認証エラーメッセージ

**機能・操作：**
1. ログインIDとパスワードを入力する。
2. 必須入力・入力形式をフロントエンドで確認する。
3. `POST /api/auth/login` で認証する。
4. 認証成功後、`GET /api/auth/me` 等で取得したサーバー側ロール・初回パスワード変更状態に従って遷移する。
5. 管理者は管理者画面、生徒は生徒ホーム、教員はクラス選択画面へ遷移する。
6. 初回パスワード変更が必要な場合は、ロール別画面より先にパスワード変更画面へ遷移する。
7. 認証失敗時は、IDの存在有無などを推測できない共通メッセージを表示する。
8. ログイン処理中はボタンを無効化し、二重送信を防止する。

**権限・セキュリティ：**
- ロールはリクエスト値や画面側の選択値で決定せず、DBに保存されたユーザー情報からサーバー側で判定する。
- パスワードは安全なハッシュで照合し、平文保存・平文ログ出力を禁止する。
- 認証成功時にサーバー側セッションを発行する。
- 未認証状態でログイン後画面のAPIを利用できないようにする。

**関連API候補：**
- `POST /api/auth/login`
- `GET /api/auth/me`
- `POST /api/auth/logout`

**担当範囲：**
- 上記HTML・CSS・JavaScript
- 認証Router・Service・Schemaのうちログイン処理
- 認証APIの単体テスト
- パスワード変更画面担当者と認証状態・遷移条件を共有する

### 6-6-2. パスワード変更画面

**画面名：** パスワード変更画面  
**HTML：** `frontend/pages/password-change.html`  
**CSS：** `frontend/css/pages/password-change.css`  
**JavaScript：** `frontend/js/pages/password-change.js`  
**利用ロール：** administrator / teacher / student  
**担当：** 担当者A（ログイン画面と同一担当）

**目的：**
管理者から配布された初期パスワードを、利用者本人が初回ログイン後に変更する。認証済み利用者のパスワード再設定にも利用できる。

**表示項目：**
- 現在のパスワード入力欄（初回変更時の扱いは認証方式に合わせる）
- 新しいパスワード入力欄
- 新しいパスワード確認欄
- 保存ボタン
- 入力条件・エラーメッセージ

**機能・操作：**
1. 新しいパスワードと確認用パスワードを入力する。
2. 必須入力・文字数・一致を確認する。
3. サーバー側でもパスワードポリシーを検証する。
4. `POST /api/auth/password` で変更する。
5. 成功時は初回変更必須状態を解除し、ログインユーザーのロールに応じた画面へ遷移する。
6. 変更失敗時は入力内容を保持し、理由を表示する。ただし機密情報は表示しない。

**権限・セキュリティ：**
- ログイン済みユーザー本人のパスワードだけを変更できる。
- 新しいパスワードをログ・レスポンスに含めない。
- DBにはハッシュ値のみ保存する。
- 管理者による再設定は、本人の現在パスワードを知らなくても実行できる別の管理者操作として扱い、初期パスワードの配布方法を統一する。

**関連API候補：**
- `POST /api/auth/password`
- 管理者による再設定は管理者アカウントAPIの一部として別途定義する。

**担当範囲：**
- 上記HTML・CSS・JavaScript
- パスワード変更APIのSchema・Service・Router
- ログイン担当者と初回変更フラグ・遷移先を調整する

### 6-6-3. 管理者アカウント管理画面

**画面名：** 管理者アカウント管理画面  
**HTML：** `frontend/pages/admin-users.html`  
**CSS：** `frontend/css/pages/admin-users.css`  
**JavaScript：** `frontend/js/pages/admin-users.js`  
**利用ロール：** administrator  
**担当：** 担当者B（管理者機能担当）

**目的：**
管理者が教員・生徒のアカウントを作成してログイン情報を配布し、利用状況・所属・担当クラスを管理する。一般利用者向けの新規登録画面は作成しない。

**表示項目：**
- アカウント一覧（氏名・ログインID・ロール・アカウント状態）
- 生徒の所属クラス
- 教員の担当クラス
- 検索欄・ロール絞り込み・状態絞り込み
- 新規作成・編集・無効化・パスワード再設定の操作
- 登録・更新結果の通知

**機能・操作：**
1. 教員アカウントを作成する（氏名・ログインID・必要に応じてメールアドレス）。
2. 生徒アカウントを作成する（氏名・ログインID・所属クラス・必要に応じてメールアドレス）。
3. アカウント作成時に初期パスワードを発行し、本人へ安全な方法で配布する。
4. アカウント情報を検索・一覧表示する。
5. 氏名・メールアドレス・所属など、許可された項目を編集する。
6. 生徒をクラスに所属させる。
7. 教員に担当クラスを割り当てる。複数クラス担当を許可する。
8. アカウントを無効化・再有効化する。物理削除は原則行わない。
9. パスワード再設定を実行し、新しい初期パスワードを安全に配布する。
10. 操作成功・失敗を画面に表示する。

**権限・セキュリティ：**
- 管理者のみアクセス可能とし、API側でもadministratorロールを検証する。
- 教員・生徒が自分でロールを選択して登録する機能を設けない。
- 初期パスワードをDBに平文保存しない。
- アカウント無効化後は新規ログインを拒否する。
- 管理者アカウント自体の初期作成・復旧方法は、一般の管理者画面とは別に安全な初期セットアップ手順を定義する。

**関連API候補：**
- `GET /api/admin/users`
- `POST /api/admin/users`
- `PATCH /api/admin/users/{user_id}`
- `PATCH /api/admin/users/{user_id}/status`
- `POST /api/admin/users/{user_id}/password-reset`
- `GET /api/classes`
- `GET /api/teacher/classes`
- 教員の担当クラスは `PATCH /api/admin/users/{user_id}` の `class_ids` で一括更新する。担当クラス一覧は `GET /api/teacher/classes` で取得する。

**DBとの関係：**
- `users`：ログインID・パスワードハッシュ・氏名・ロール・アカウント状態・初回パスワード変更状態・作成者
- `classes`：クラス情報
- `teacher_classes`：教員と担当クラスの対応
- `users.class_id`：生徒の所属クラス
- `users.created_by_user_id`：アカウントを作成した管理者
- `auth_sessions`：ログインセッションのトークンハッシュ・有効期限。ログアウト、パスワード変更、アカウント無効化時にサーバー側で失効させる

**DB変更内容：**
- `sql/tables/02_users.sql` にadministratorロール、`must_change_password`、`created_by_user_id` を反映済み。
- 既存DB用の変更SQLは `sql/migrations/01_add_admin_account_support.sql`。
- ローカル開発用の管理者seedは `sql/seeds/02_users.sql` で用意する。
- `auth_sessions` の新規DB定義は `sql/tables/10_auth_sessions.sql`、既存DB用Migrationは `sql/migrations/02_add_auth_sessions.sql`。

**担当範囲：**
- 上記HTML・CSS・JavaScript
- 管理者アカウント管理のRouter・Service・Schema
- 管理者APIの単体テスト
- `users`・`classes`・`teacher_classes` の既存定義を確認し、DB変更案が必要な場合は統括担当へ提示する
- 認証共通処理・DB共通ファイルを単独判断で変更しない

### 6-6-4. 生徒ホーム画面

**画面名：** 生徒ホーム画面  
**HTML：** `frontend/pages/student-home.html`  
**CSS：** `frontend/css/pages/student-home.css`  
**JavaScript：** `frontend/js/pages/student-home.js`  
**利用ロール：** student  
**担当：** 担当者C（生徒機能担当）

**目的：**
生徒が志望企業・応募状況・選考予定・選考メモを一元管理する。REQ-01・REQ-02および生徒本人向けの直近スケジュール表示を担当する。

**表示項目：**
- ログイン中の生徒氏名
- 応募企業一覧（企業名・志望職種・選考ステータス・応募日）
- 応募社数・内定社数
- 直近7日間の面接・説明会・適性検査・提出締切等の予定
- 予定の日付・時刻・企業名・予定種別・場所
- 各応募に紐づく選考メモ・振り返りの有無
- 教員からの指導記録（閲覧のみ）

**機能・操作：**
1. 応募企業を登録する。既存企業を検索・選択できるようにし、必要に応じて企業マスタ登録を行う。
2. 応募企業ごとに志望職種・応募日・選考ステータスを登録・編集する。
3. 応募情報を削除する前に確認モーダルを表示する。
4. 選考ステータスを更新する。
5. 企業ごとに選考予定を登録・編集・取消する。予定種別は説明会・書類提出締切・適性検査・面接・その他を扱う。
6. 予定の日時・終了日時・場所・補足を入力できる。
7. 選考イベントごとに選考メモ・振り返り・次のアクションを登録・編集する。
8. 教員からの指導記録を閲覧する。生徒は指導記録を編集・削除できない。
9. 直近スケジュールには、今日から7日間（今日を含む）の予定を日時順に表示する。
10. 取消済み・完了済みの予定は、直近の未対応予定一覧から除外する。必要に応じて履歴として別表示する。
11. 予定がない場合は空状態メッセージを表示する。
12. 応募・予定・メモの登録や更新が成功したら、画面表示と活動履歴を更新する。

**REQとの対応：**
- REQ-01：志望企業登録・状況更新
- REQ-02：選考メモ・振り返り記録
- 追加機能：生徒本人の直近スケジュール表示

**権限・セキュリティ：**
- ログイン中の生徒本人の応募・選考・予定・メモだけを取得・操作できる。
- student_idを画面から送信された値だけで信用せず、認証ユーザーIDからサーバー側で決定する。
- 教員指導記録は閲覧のみとする。
- 他の生徒のデータをID指定で取得・更新できないようにする。

**関連API候補：**
- `GET /api/companies`
- `POST /api/companies`
- `GET /api/applications`
- `POST /api/applications`
- `PATCH /api/applications/{application_id}`
- `DELETE /api/applications/{application_id}`
- `GET /api/applications/{application_id}/events`
- `POST /api/applications/{application_id}/events`
- `PATCH /api/selection-events/{event_id}`
- `GET /api/applications/{application_id}/memos`
- `POST /api/applications/{application_id}/memos`
- `PATCH /api/selection-memos/{memo_id}`
- `GET /api/students/me/schedule?from=...&to=...`
- `GET /api/students/me/guidance-records`

**DBとの関係：**
- `companies`：企業マスタ
- `applications`：生徒ごとの応募・選考状況
- `selection_events`：面接・締切等の日程
- `selection_memos`：選考メモ・振り返り
- `student_activity_logs`：生徒による就活情報の更新履歴
- `guidance_records`：教員からの指導記録（閲覧）

**担当範囲：**
- 上記HTML・CSS・JavaScript
- REQ-01・REQ-02のRouter・Service・Schema
- 生徒用予定取得API
- 登録・更新・削除・権限の単体テスト
- 教員画面担当者とステータス値・予定データ・活動履歴の定義を共有する

### 6-6-5. 教員クラス選択画面

**画面名：** 教員クラス選択画面  
**HTML：** `frontend/pages/teacher-class-select.html`  
**CSS：** `frontend/css/pages/teacher-class-select.css`  
**JavaScript：** `frontend/js/pages/teacher-class-select.js`  
**利用ロール：** teacher  
**担当：** 担当者D（教員クラス選択担当）

**目的：**
ログイン中の教員が、自分に割り当てられた担当クラスから管理対象を選択する。

**表示項目：**
- 教員氏名
- 担当クラス一覧
- クラス名・学年・在籍生徒数
- クラス選択ボタン
- 担当クラスがない場合の案内

**機能・操作：**
1. ログイン中の教員に割り当てられたクラスだけを取得する。
2. クラスごとの基本情報・在籍生徒数を表示する。
3. クラスを選択すると、選択したclass_idを引き継いで教員ダッシュボードへ遷移する。
4. 担当クラスがない場合は、管理者に割り当てを依頼する案内を表示する。
5. 戻る・ログアウト操作を提供する。

**権限・セキュリティ：**
- `teacher_classes` に登録された担当クラスだけを表示する。
- URLやJavaScriptから任意のclass_idを指定されても、以降のAPIで担当権限を再検証する。
- 生徒・管理者は教員用画面へアクセスできない。

**関連API候補：**
- `GET /api/teacher/classes`
- `GET /api/teacher/classes/{class_id}/summary`（必要に応じて）
- `GET /api/auth/me`

**DBとの関係：**
- `users`：教員情報
- `classes`：クラス情報
- `teacher_classes`：教員と担当クラスの対応
- `users.class_id`：生徒の所属クラス

**担当範囲：**
- 上記HTML・CSS・JavaScript
- 担当クラス一覧取得APIのRouter・Service・Schema
- 担当クラス以外を取得できないことのテスト
- 教員ダッシュボード担当者へclass_idの受け渡し方法を共有する

### 6-6-6. 教員ダッシュボード画面

**画面名：** 教員ダッシュボード画面  
**HTML：** `frontend/pages/teacher-dashboard.html`  
**CSS：** `frontend/css/pages/teacher-dashboard.css`  
**JavaScript：** `frontend/js/pages/teacher-dashboard.js`  
**利用ロール：** teacher  
**担当：** 担当者E（教員ダッシュボード・学生詳細担当）

**目的：**
教員が選択した担当クラスの就職活動状況を一覧・集計し、要フォロー学生や直近予定を把握して、必要な生徒の詳細確認・指導につなげる。REQ-03・REQ-04および追加2機能を担当する。

**表示項目：**
- 選択中のクラス名・学年
- 在籍生徒数
- 活動中の生徒数
- 応募社数・内定社数・内定者数などの集計
- 生徒一覧（氏名・応募社数・内定社数・選考状況・最終活動日）
- 要フォロー学生数・要フォロー対象一覧
- 直近7日間のクラス全体の面接・説明会・適性検査・提出締切等の予定
- 予定の日付・時刻・企業名・生徒名・予定種別

**機能・操作：**
1. 選択中クラスの基本情報・就活状況を取得する。
2. クラス全体の応募・内定等の集計を表示する。
3. 生徒ごとの応募社数・内定社数・選考状況を一覧表示する。
4. 生徒名検索、活動状況による絞り込み、応募社数・内定社数・最終活動日等による並び替えを行う。
5. 要フォロー学生を一覧の上部または専用エリアで強調表示する。
6. 要フォロー対象をクリックすると、対象生徒の詳細モーダルを開く。
7. 直近スケジュールは担当クラスの生徒に紐づく予定を今日から7日間（今日を含む）取得し、日時順に表示する。
8. 予定から対象生徒の詳細モーダルを開けるようにする。
9. クラス切り替え操作でクラス選択画面へ戻る。
10. データ取得中・データなし・APIエラーをそれぞれ区別して表示する。

**要フォロー学生アラート仕様：**
- 条件A：応募中の企業が0社。
- 条件B：生徒本人による就活データの最終更新から14日以上経過。
- AまたはBのどちらかに該当する生徒を要フォロー対象とする。
- 「応募中」は、原則として applications.status が `applied`、`document_screening`、`aptitude_test`、`first_interview`、`second_interview`、`final_interview` のいずれかである状態とする。`interested` は応募前の検討段階、`offered` は内定、`rejected` は不採用、`withdrawn` は辞退として応募中社数に含めない。
- 14日判定にはログイン日時ではなく、`student_activity_logs` に記録された生徒本人の就活データ更新日時を使用する。
- 既存ビュー `vw_student_follow_up` は14日以上未更新の判定に利用できる。ただし「応募中0社」は applications の集計が必要なため、Service側でビューの結果と応募状況を統合して最終判定する。
- 教員が担当するクラスの生徒だけを判定・表示する。
- アラートには該当理由（応募中0社／14日以上更新なし／両方）を表示する。
- 条件を解消した場合は次回取得時にアラートを解除する。アラート状態を別テーブルに重複保存しない。

**直近スケジュール表示仕様：**
- 対象期間は今日から7日間（今日を含む）。
- `selection_events.status = 'scheduled'` の予定だけを対象とする。
- `scheduled_at` の昇順で表示する。
- 予定種別は説明会・書類提出締切・適性検査・面接・その他を表示上の日本語ラベルに変換する。
- 生徒名・企業名・予定タイトル・日時を表示する。
- 担当クラス外の生徒の予定を含めない。
- 予定がない場合は空状態メッセージを表示する。

**権限・セキュリティ：**
- teacherロールのみアクセス可能とする。
- class_idがログイン教員の担当クラスであることをAPI側で毎回確認する。
- student_idを受け取る詳細APIも、対象生徒が担当クラスに所属することを検証する。
- 集計値・アラート・スケジュールをフロントエンドだけで算出して権限判定しない。

**関連API候補：**
- `GET /api/teacher/dashboard?class_id={class_id}`
- `GET /api/teacher/classes/{class_id}/students`
- `GET /api/teacher/classes/{class_id}/follow-ups`
- `GET /api/teacher/classes/{class_id}/schedule?from=...&to=...`
- `GET /api/teacher/students/{student_id}`
- `GET /api/teacher/students/{student_id}/guidance-records`
- `POST /api/teacher/students/{student_id}/guidance-records`
- `PATCH /api/teacher/guidance-records/{record_id}`

**DBとの関係：**
- `users`・`classes`・`teacher_classes`：担当クラス・生徒情報
- `applications`：応募・選考状況・社数集計
- `selection_events`：直近スケジュール
- `student_activity_logs`・`vw_student_follow_up`：最終活動日・14日以上未更新判定
- `guidance_records`：指導記録

**担当範囲：**
- 上記HTML・CSS・JavaScript
- REQ-03・REQ-04のRouter・Service・Schema
- 要フォロー判定・クラス予定取得API
- 学生詳細モーダルの実装
- ダッシュボード集計・アラート・予定・詳細表示のテスト
- 生徒ホーム担当者と選考ステータス・予定・活動ログの共通定義を調整する

### 6-6-7. 画面担当者の分担・共通作業ルール

画面単位で担当者を分ける場合は、次の5担当を基本とする。実際の氏名・GitHubアカウントはチーム内で割り当てる。

| 担当 | 対象画面・機能 | 主な責任 |
|---|---|---|
| 担当者A | `login.html`・`password-change.html` | 認証・ログイン・パスワード変更 |
| 担当者B | `admin-users.html` | 管理者による教員・生徒アカウント管理 |
| 担当者C | `student-home.html` | REQ-01・REQ-02・生徒向け直近スケジュール |
| 担当者D | `teacher-class-select.html` | 担当クラス一覧・クラス選択 |
| 担当者E | `teacher-dashboard.html`・`mdl-student-detail` | REQ-03・REQ-04・要フォローアラート・教員向け直近スケジュール |

**担当者の作業範囲：**
1. 担当画面の仕様・表示項目・操作を確認する。
2. 担当画面のHTML・CSS・JavaScriptを作成する。
3. 担当機能のAPI URL・HTTPメソッド・Request・Response・エラー形式を決める。
4. `sql/` の既存テーブル・カラム・制約を確認する。
5. 担当機能のModel・Schema・Service・Routerを実装する。
6. API単体テストを行う。
7. 画面からAPIを接続し、登録・取得・更新・削除を確認する。
8. 権限・入力エラー・通信エラー・空データを確認する。
9. 担当画面の結合テストを行い、Pull Requestを作成する。

**ファイル競合を防ぐルール：**
- 同じHTML・CSS・JavaScriptを複数担当者が同時に編集しない。
- 生徒ホーム画面のREQ-01とREQ-02は同一画面を構成するため、画面ファイルの所有者は担当者Cに一本化する。機能を分担する場合も、画面統合の責任者は担当者Cとする。
- 教員ダッシュボードと学生詳細モーダルは一体で動作するため、担当者Eが画面統合の責任を持つ。
- `api.js`、`common.js`、共通CSS、DB共通接続、`main.py`、認証共通処理は画面担当者が独自判断で変更しない。
- 共通ファイルの変更が必要な場合は、統括担当と関係する担当者の合意を得る。
- API・DBの共通定義（ロール、選考ステータス、予定種別、活動ログ種別、JSONキー）は実装開始前に全担当者で固定する。
- 担当者ごとにブランチを分け、mainへ直接pushしない。
- 画面担当者が作成したAPIを別画面担当者が利用する場合、API仕様とサンプルレスポンスを共有してから接続する。

**統括担当が管理すること：**
- 画面・API・DBの共通定義
- 管理者ロール追加など共通DB変更の調整
- `main.py`・共通API通信・共通コンポーネントの統合
- 担当者間のAPI接続・結合テスト
- 仕様変更時の本書更新と全担当者への共有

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

| テーブル | 用途・管理対象 |
|---|---|
| `classes` | 学年・クラス |
| `users` | administrator / teacher / student の全アカウント、初回パスワード変更状態、作成者 |
| `teacher_classes` | 教員と担当クラスの対応 |
| `companies` | 企業マスタ |
| `applications` | 生徒ごとの応募・選考状況 |
| `selection_events` | 説明会・締切・試験・面接等の日程 |
| `selection_memos` | 選考ごとの記録・振り返り |
| `guidance_records` | 教員から生徒への指導記録 |
| `student_activity_logs` | 生徒本人による就活データ更新履歴 |

ビュー：`vw_student_follow_up`

- アカウント種別は `users.role` で管理し、administrator専用テーブルは追加しない。
- 生徒の所属クラスは `users.class_id`、教員の担当クラスは `teacher_classes` で管理する。
- `users.must_change_password` は初回ログイン時の変更必須状態を管理する。
- `users.created_by_user_id` はアカウントを作成した管理者を記録する。初期管理者はNULLとする。
- アカウント無効化は `users.account_status` を使用し、原則として物理削除しない。

※ テーブルの詳細なカラム・型・制約は必ず該当するSQLファイルを確認する。本一覧はテーブルの存在を示すものであり、カラム仕様の代わりにはならない。

## 10-4. SQLファイルの管理

- テーブル定義（新規DB構築用）は `sql/tables/` に配置する。
- 既存DBへの構造変更は `sql/migrations/` に追加し、適用済みmigrationを再実行しない。
- ビュー定義は `sql/views/` に配置する。
- 初期・ローカル開発用データは `sql/seeds/` に配置する。
- SQL変更後はModel・Service・Schema・APIとの整合性を確認する。
- 本番・共有環境のDBを変更する前に、バックアップ・変更内容・影響範囲・ロールバック方法を確認する。
- `CREATE TABLE IF NOT EXISTS` は既存テーブルのカラムを更新しない。既存DBには対応するmigrationを適用する。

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

-   管理者・学生・教員のロールをサーバー側で判定する。
-   ロールの値やアカウント状態はDB定義を正とする。
-   アカウントは管理者が事前作成・配布し、一般利用者向けの自己登録機能は設けない。
- `users.role` は `administrator`・`teacher`・`student` を使用する。
- アカウントは管理者が事前作成・配布し、一般利用者向けの自己登録機能は設けない。
- 初回ログイン・管理者によるパスワード再設定後は `users.must_change_password = 1` とし、変更成功後に0へ更新する。
- 作成者は `users.created_by_user_id` に記録する。初期管理者はNULLとする。
- 管理者は教員・生徒アカウントのみ作成できる。通常の管理者画面からadministratorを追加作成する機能は提供しない。
- 初期管理者はローカル開発ではseedで用意し、本番では環境に応じた安全な初期セットアップ手順で作成する。
-   パスワードを平文で保存しない。安全なパスワードハッシュを使用する。
-   認証失敗時に内部情報やパスワードの存在を推測できる詳細を表示しない。
-   ログアウト時はサーバー側の認証状態も無効化する。
-   管理者はアカウント管理機能を利用できる。教員・生徒の業務データへのアクセス範囲は管理者権限として別途明示する。
-   教員は担当クラスの学生情報だけを参照できるようにする。
-   学生は自分自身の応募・選考情報だけを操作できるようにする。
-   URLを直接入力しても、サーバー側の認可を通過しなければデータを取得できないようにする。

## 11-3. DBとの対応

- ユーザー情報・ロール・初回変更状態・作成者は `sql/tables/02_users.sql` を確認する。
- 教員と担当クラスの関係は `sql/tables/03_teacher_classes.sql` を確認する。
- 既存DBへの変更は `sql/migrations/01_add_admin_account_support.sql` を一度だけ適用する。
- ローカル開発用の初期管理者は `sql/seeds/02_users.sql` の `admin01`（初期パスワード `JsmTest123!`）を使用できる。これはローカル専用であり、本番環境では使用しない。
- テーブル構造を推測して認証処理を実装しない。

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

## 管理者：アカウント管理

目的：
- 管理者が教員・生徒アカウントを事前に作成して配布する。
- 生徒のクラス所属と教員の担当クラスを管理する。
- アカウントの有効・無効と初期パスワード再設定を管理する。
- 一般利用者向けの自己登録は提供しない。

主なUI： `admin-users.html`、アカウント登録・編集・パスワード再設定モーダル

API候補：

| メソッド | URL | 用途 |
|---|---|---|
| GET | `/api/admin/users` | アカウント一覧・検索 |
| POST | `/api/admin/users` | 教員・生徒アカウント作成 |
| PATCH | `/api/admin/users/{user_id}` | アカウント情報更新 |
| PATCH | `/api/admin/users/{user_id}/status` | 有効・無効の切り替え |
| POST | `/api/admin/users/{user_id}/password-reset` | 初期パスワード再設定 |
| GET | `/api/teacher/classes` | 教員の担当クラス取得 |
| GET | `/api/classes` | クラス一覧取得 |

注意事項：
- administratorロールの認可をサーバー側で必ず検証する。
- ローカル開発用の初期管理者はseedで用意する。本番環境では固定の初期パスワードを使わず、安全な初期セットアップ手順で作成する。
- 管理者画面から作成できるロールはteacherとstudentに限定する。
- APIの最終仕様と担当クラス更新方法は、既存SQLの制約を確認して確定する。

## 認証機能

主なUI： - `layout-auth` - `ui-brand-logo` - `ui-class-card`

API候補：

  メソッド   URL                    用途
  ---------- ---------------------- ----------------------
  POST       `/api/auth/login`      ログイン
  POST       `/api/auth/logout`     ログアウト
  GET        `/api/auth/me`         ログインユーザー情報
  POST       `/api/auth/password`   パスワード変更

注意事項：
- administrator・teacher・studentのロールをサーバー側で判定する。
- 初回ログイン時は `must_change_password = 1` を確認し、パスワード変更が完了するまで管理者・業務APIを利用させない。
- パスワードはArgon2idでハッシュ化し、仮パスワードを平文でDBに保存しない。
- ログインセッションは `auth_sessions` でサーバー管理し、ログアウト・パスワード変更・アカウント無効化時に失効させる。
- セッションCookieはHttpOnly・SameSite=Strictとし、本番HTTPS環境では `COOKIE_SECURE=true` を設定する。
- 認証失敗時に内部情報を表示しない。

------------------------------------------------------------------------

# 13. 画面・API・DBの対応関係

機能を実装するときは、画面・API・DBの関係を明確にする。以下のDB名はtomottiブランチの `sql/` を確認したうえで記載している。実際のカラム・制約・結合条件はSQL定義を正とする。

| 機能 | 画面 | API・関連リソース | DB・ビュー |
|---|---|---|---|
| 認証 | `login.html` | `/api/auth/login`、`/api/auth/me`、`/api/auth/logout` | `users`、`auth_sessions` |
| パスワード変更 | `password-change.html` | `/api/auth/password` | `users`、`auth_sessions` |
| 管理者アカウント管理 | `admin-users.html` | `/api/admin/users`、`/api/classes` | `users`、`classes`、`teacher_classes` |
| REQ-01 企業登録・応募管理 | `student-home.html` | `/api/companies`、`/api/applications` | `companies`、`applications` |
| REQ-02 選考メモ・振り返り | `student-home.html` 内 `mdl-memo-edit` | `/api/applications/{application_id}/memos`、選考イベントAPI | `selection_events`、`selection_memos` |
| 生徒向け直近スケジュール | `student-home.html` | `/api/students/me/schedule` | `selection_events`、`applications` |
| 教員クラス選択 | `teacher-class-select.html` | `/api/teacher/classes` | `users`、`classes`、`teacher_classes` |
| REQ-03 進捗ダッシュボード | `teacher-dashboard.html` | `/api/teacher/dashboard`、`/api/teacher/classes/{class_id}/students` | `users`、`applications`、`classes` |
| 要フォロー学生アラート | `teacher-dashboard.html` | `/api/teacher/classes/{class_id}/follow-ups` | `applications`、`student_activity_logs`、`vw_student_follow_up` |
| 教員向け直近スケジュール | `teacher-dashboard.html` | `/api/teacher/classes/{class_id}/schedule` | `selection_events`、`applications`、`users` |
| REQ-04 学生詳細・指導記録 | `teacher-dashboard.html` 内 `mdl-student-detail` | `/api/teacher/students/{student_id}`、`/api/teacher/students/{student_id}/guidance-records` | `users`、`applications`、`selection_events`、`selection_memos`、`guidance_records` |

- 同じ情報を複数のテーブルに重複保存しない。
- APIのレスポンスに含める情報は、画面で必要な項目に限定する。
- 要フォローアラートの「応募中0社」はapplicationsのステータス集計、「14日以上未更新」は既存ビューを利用し、Serviceで統合する。
- 直近スケジュールはselection_eventsを基準に取得し、applications・companies・usersを結合して画面表示に必要な情報を返す。
- 管理者ロール・初回パスワード変更状態・アカウント作成者は `users` で管理し、専用の管理者テーブルは作成しない。

------------------------------------------------------------------------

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
