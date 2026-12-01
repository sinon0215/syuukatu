# JSM（Job Support Management）開発仕様書・開発手順書

## 1. このドキュメントの目的

このドキュメントは、JSM（Job Support Management）の開発における共通仕様・画面仕様・API仕様・DB仕様・開発手順を定義する。

今回の開発では、機能ごとに担当者を分けて並行開発する。

そのため、担当者ごとに命名規則・APIの受け渡し方法・データ形式・ファイル構成が異なると、機能を結合する際にエラーが発生する可能性がある。

これを防ぐため、全担当者が本ドキュメントを共通の開発基準として使用する。

### 1-1. 開発の基本方針

1. 機能ごとに担当者を分けて開発する。
2. フロントエンドとバックエンドのAPI仕様は実装前に決定する。
3. 画面・コンポーネントの命名規則を統一する。
4. APIのURL・HTTPメソッド・リクエスト・レスポンスを統一する。
5. DBへのアクセスはバックエンド経由で行う。
6. DB接続・セッション管理は共通処理を使用する。
7. 共通ファイルは担当者の判断だけで変更しない。
8. 各機能は単体テスト・結合テストを行ってから完了とする。
9. 仕様変更が発生した場合は本ドキュメントも更新する。

### 1-2. 仕様と実装進捗の区別

本ドキュメントには、今後実装する機能の仕様も記載する。

そのため、仕様が記載されていることを実装完了の意味として扱わない。

実装状況は以下で管理する。

| 状態 | 意味 |
|---|---|
| 未着手 | 実装を開始していない |
| 実装中 | 実装作業を進めている |
| 実装完了 | コードの実装が完了している |
| テスト完了 | 単体・結合テストが完了している |
| 保留 | 仕様や依存関係の確認が必要 |

---

# 2. 開発環境・技術構成

| 分類 | 技術 |
|---|---|
| OS | Ubuntu 24.04 LTS（WSL2） |
| エディタ | Visual Studio Code |
| バックエンド | Python 3.12 |
| Webフレームワーク | FastAPI |
| APIサーバー | Uvicorn |
| フロントエンド | HTML / CSS / JavaScript |
| CSSフレームワーク | Bootstrap（CDN） |
| データベース | MariaDB |
| ORM | SQLAlchemy |
| DBドライバ | PyMySQL |
| 環境変数 | python-dotenv |
| バージョン管理 | Git / GitHub |

### 2-1. 開発時の共通ルール

- Dockerは使用しない。
- フロントエンドとバックエンドを分離する。
- フロントエンドからMariaDBへ直接接続しない。
- API通信はHTTPとJSONを基本とする。
- DB接続情報は `.env` で管理する。
- DB操作はSQLAlchemyを使用する。
- DBセッションは共通の `get_db()` を使用する。
- 入力値の検証はバックエンドでも必ず実施する。
- 認証・権限確認はフロントエンドだけに依存しない。

---

# 3. プロジェクトのディレクトリ構成

## 3-1. 現在の基本構成

GitHubの現状を基準とした構成は以下のとおり。

```text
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
│
├── frontend/
│   ├── pages/
│   │   └── index.html
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│
├── sql/
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── items.md
```

## 3-2. 今後の標準構成

機能が増えた場合は、以下の構成を基本とする。

```text
jsmsystem/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── companies.py
│   │   │   ├── applications.py
│   │   │   ├── memos.py
│   │   │   ├── teacher_dashboard.py
│   │   │   └── guidance.py
│   │   │
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── company_service.py
│   │   │   ├── application_service.py
│   │   │   ├── memo_service.py
│   │   │   └── guidance_service.py
│   │   │
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── company.py
│   │   │   ├── application.py
│   │   │   ├── memo.py
│   │   │   ├── student.py
│   │   │   └── guidance.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── company.py
│   │   │   ├── application.py
│   │   │   ├── memo.py
│   │   │   ├── dashboard.py
│   │   │   └── guidance.py
│   │   │
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   └── session.py
│   │   │
│   │   └── main.py
│   │
│   └── tests/
│
├── frontend/
│   ├── pages/
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── student-home.html
│   │   ├── company-list.html
│   │   ├── teacher-dashboard.html
│   │   └── student-detail.html
│   │
│   ├── components/
│   │   ├── layout/
│   │   ├── nav/
│   │   ├── ui/
│   │   ├── tbl/
│   │   ├── mdl/
│   │   └── chart/
│   │
│   ├── css/
│   │   ├── common.css
│   │   ├── components.css
│   │   └── pages/
│   │
│   ├── js/
│   │   ├── api.js
│   │   ├── common.js
│   │   ├── components.js
│   │   └── pages/
│   │
│   └── images/
│
├── sql/
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── items.md
```

※ これは今後の標準構成であり、すべてのファイルが現時点で存在するわけではない。新規作成するときは既存構成を確認してから追加する。

---

# 4. 命名規則

全担当者は以下の命名規則を使用する。

## 4-1. 基本的な命名規則

| 対象 | 命名規則 | 例 |
|---|---|---|
| HTMLファイル | kebab-case | `student-home.html` |
| CSSファイル | kebab-case | `student-home.css` |
| JavaScriptファイル | kebab-case | `student-home.js` |
| Pythonファイル | snake_case | `company_service.py` |
| Python関数 | snake_case | `get_company_list()` |
| Python変数 | snake_case | `company_id` |
| Pythonクラス | PascalCase | `CompanyCreate` |
| DBテーブル | snake_case・複数形 | `companies` |
| DBカラム | snake_case | `company_name` |
| JSONキー | snake_case | `company_name` |
| HTMLのid | kebab-case | `ui-search-bar-student` |
| HTMLのclass | kebab-case | `ui-search-bar` |
| JavaScript関数 | camelCase | `fetchCompanies()` |
| JavaScript変数 | camelCase | `companyList` |
| JavaScript定数 | UPPER_SNAKE_CASE | `API_BASE_URL` |
| API URL | 小文字・複数形の名詞 | `/api/companies` |

## 4-2. JavaScriptの関数命名

処理内容に応じて、以下の動詞を使用する。

| 接頭語 | 役割 | 例 |
|---|---|---|
| `fetch` | APIなどからデータを取得 | `fetchCompanies()` |
| `render` | 画面に描画 | `renderCompanyList()` |
| `open` | モーダルなどを開く | `openCompanyModal()` |
| `close` | モーダルなどを閉じる | `closeCompanyModal()` |
| `save` | 保存処理 | `saveCompany()` |
| `create` | 新規作成 | `createCompany()` |
| `update` | 更新処理 | `updateApplication()` |
| `delete` | 削除処理 | `deleteCompany()` |
| `validate` | 入力値検証 | `validateCompanyForm()` |
| `handle` | イベント処理 | `handleSubmit()` |

例：

```javascript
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

## 4-3. Pythonの命名

Python側はPythonの標準的な命名規則に従う。

```python
def get_company_list():
    pass


def create_company():
    pass


class CompanyCreate:
    pass
```

JavaScriptのcamelCaseをPython側に持ち込まない。

## 4-4. JSON・DBの命名

JSONキーとDBカラムはsnake_caseに統一する。

正しい例：

```json
{
    "company_id": 1,
    "company_name": "株式会社サンプル",
    "next_event_date": "2026-12-10"
}
```

間違った例：

```json
{
    "companyId": 1,
    "companyName": "株式会社サンプル"
}
```

JavaScript側でもJSONのキー名は変換せずに使用する。

```javascript
console.log(company.company_name);
```

---

# 5. UIコンポーネントの命名規則

モックで定義されたコンポーネント命名規則を正式な共通ルールとする。

コンポーネントの役割と再利用範囲を明確にするため、必ずプレフィックスを付ける。

## 5-1. プレフィックス一覧

| プレフィックス | 意味・役割 | 再利用範囲 | 命名例 |
|---|---|---|---|
| `layout-` | 画面全体の枠組み | アプリ全体 | `layout-auth` |
| `nav-` | ナビゲーション | ロールごと | `nav-sidebar` |
| `ui-` | 汎用UIパーツ | 全画面 | `ui-search-bar` |
| `tbl-` | テーブル | データ種別ごと | `tbl-student-apps` |
| `mdl-` | モーダル | 操作ごと | `mdl-company-add` |
| `chart-` | グラフ | ダッシュボード等 | `chart-offer-ratio` |

## 5-2. コンポーネント名のルール

- すべて小文字とハイフンで記述する。
- 役割が分かる英単語を使用する。
- 同じ用途の部品は同じコンポーネント名を使用する。
- 再利用する部品は共通コンポーネントとして管理する。
- 画面固有の要素は、共通部品と混同しない名前にする。

## 5-3. コンポーネントの配置

| 種類 | 配置先 |
|---|---|
| `layout-` | `frontend/components/layout/` |
| `nav-` | `frontend/components/nav/` |
| `ui-` | `frontend/components/ui/` |
| `tbl-` | `frontend/components/tbl/` |
| `mdl-` | `frontend/components/mdl/` |
| `chart-` | `frontend/components/chart/` |

ファイル名もコンポーネント名と一致させる。

例：

```text
frontend/components/
├── layout/
│   ├── layout-auth.html
│   └── layout-app.html
│
├── nav/
│   ├── nav-sidebar.html
│   ├── nav-sidebar-menu.html
│   └── nav-top-header.html
│
├── ui/
│   ├── ui-brand-logo.html
│   ├── ui-search-bar.html
│   ├── ui-status-badge.html
│   ├── ui-kpi-card.html
│   ├── ui-page-header.html
│   └── ui-modal-footer-actions.html
│
├── tbl/
│   ├── tbl-student-apps.html
│   ├── tbl-teacher-students.html
│   └── tbl-detail-apps.html
│
├── mdl/
│   ├── mdl-company-add.html
│   ├── mdl-memo-edit.html
│   └── mdl-student-detail.html
│
└── chart/
    ├── chart-offer-ratio.html
    └── chart-job-dist.html
```

※ 現在のフロントエンドはHTMLを直接配信する構成であり、PHPのincludeは使用しない。コンポーネントをHTMLファイルに分離する場合は、読み込み方法・初期化方法を共通化する。コンポーネント読み込み処理が未実装の段階で、各担当者が独自の読み込み方法を作らない。

## 5-4. HTMLのid・class

HTMLのidとclassにもコンポーネント名を使用する。

```html
<div class="ui-search-bar" id="ui-search-bar-student">
    ...
</div>
```

同じコンポーネントを複数配置する場合、classは共通名、idは画面内で重複しない名前にする。

```html
<div class="ui-status-badge" id="ui-status-badge-application-1">
    書類選考
</div>
```

---

# 6. モックに基づくコンポーネント一覧

以下はモックで定義されたコンポーネントを基準とする。

## 6-1. 共通パーツ

| コンポーネント | 用途 |
|---|---|
| `nav-sidebar` | 左側メニュー全体 |
| `ui-brand-logo` | JSMロゴ |
| `ui-mode-indicator` | 学生・教員モード表示 |
| `nav-sidebar-menu` | サイドバーメニュー |
| `ui-status-indicator` | デモデータ表示バッジ |
| `nav-top-header` | 上部ヘッダー |

## 6-2. 学生マイページ

| コンポーネント | 用途 |
|---|---|
| `layout-app` | ログイン後の画面枠 |
| `ui-page-header` | 画面タイトル・操作ボタン |
| `ui-alert-banner` | 直近のスケジュール通知 |
| `tbl-student-apps` | 応募企業・選考状況一覧 |
| `tbl-row-student-app` | テーブルの各行 |
| `ui-status-badge` | 選考ステータス表示 |
| `ui-btn-edit` | 更新・メモ編集ボタン |

## 6-3. 企業登録モーダル（REQ-01）

| コンポーネント | 用途 |
|---|---|
| `mdl-company-add` | 企業登録モーダル |
| `ui-input-text` | テキスト入力 |
| `ui-select-status` | 選考ステータス選択 |
| `ui-input-date` | 日付入力 |
| `ui-modal-footer-actions` | モーダル操作ボタン |

## 6-4. 選考メモ・振り返り（REQ-02）

| コンポーネント | 用途 |
|---|---|
| `mdl-memo-edit` | 選考メモ編集モーダル |
| `ui-select-status` | 選考ステータス選択 |
| `ui-input-date` | 次回選考日 |
| `ui-textarea-memo` | 選考メモ入力 |
| `ui-ai-advice-box` | AIアドバイス表示 |
| `ui-modal-footer-actions` | 保存・閉じるボタン |

## 6-5. 教員ダッシュボード（REQ-03）

| コンポーネント | 用途 |
|---|---|
| `ui-page-header` | 画面見出し |
| `ui-kpi-card` | 人数・内定率などの数値 |
| `chart-offer-ratio` | クラス内定状況グラフ |
| `chart-job-dist` | 志望職種別分布グラフ |
| `ui-filter-tabs` | クイック絞り込み |
| `ui-search-bar` | 検索・絞り込み |
| `tbl-teacher-students` | クラス学生一覧 |
| `ui-alert-badge` | 要フォローバッジ |
| `ui-btn-detail` | 学生詳細ボタン |

## 6-6. 学生詳細・指導記録（REQ-04）

| コンポーネント | 用途 |
|---|---|
| `mdl-student-detail` | 学生詳細モーダル |
| `tbl-detail-apps` | 学生の応募企業一覧 |
| `ui-status-badge` | 選考状況 |
| `ui-inline-memo-form` | 教員指導メモ入力 |
| `ui-memo-history-list` | 指導履歴一覧 |
| `ui-class-card` | クラス選択カード |
| `ui-search-bar` | 学生検索 |
| `ui-btn-delete` | 登録企業削除ボタン |

## 6-7. 再利用ルール

以下は複数画面で共通利用する。

- `ui-brand-logo`
- `ui-search-bar`
- `ui-status-badge`
- `ui-kpi-card`
- `ui-modal-footer-actions`
- `ui-page-header`
- `nav-sidebar`
- `nav-top-header`

同じ見た目・同じ役割の部品を画面ごとに複製しない。

表示内容やサイズが異なる場合は、共通コンポーネントの引数・属性・修飾クラスで対応する。

---

# 7. 画面とファイルの命名規則

原則として、1画面につきHTML・CSS・JavaScriptを1セット作成する。

例：学生マイページ

```text
frontend/
├── pages/
│   └── student-home.html
│
├── css/pages/
│   └── student-home.css
│
└── js/pages/
    └── student-home.js
```

例：企業一覧画面

```text
frontend/
├── pages/
│   └── company-list.html
│
├── css/pages/
│   └── company-list.css
│
└── js/pages/
    └── company-list.js
```

### 7-1. 画面専用ファイルのルール

- HTML・CSS・JavaScriptは同じ画面名にする。
- 画面固有の処理は画面専用JavaScriptに記述する。
- 共通処理は `common.js` または専用の共通ファイルにまとめる。
- API通信の共通処理は `api.js` にまとめる。
- 画面ごとに独自のAPI通信ルールを作らない。
- 共通CSSと画面専用CSSを分離する。

### 7-2. HTMLからの読み込み例

```html
<link rel="stylesheet" href="/css/common.css">
<link rel="stylesheet" href="/css/pages/student-home.css">

<script src="/js/api.js" defer></script>
<script src="/js/common.js" defer></script>
<script src="/js/pages/student-home.js" defer></script>
```

※ 実際のURLはFastAPIの静的ファイル配信設定に合わせる。

---

# 8. API共通設計

フロントエンドとバックエンドの接続エラーを防ぐため、API仕様を統一する。

APIの仕様は実装前に決定し、フロントエンド担当者とバックエンド担当者が同じ仕様書を使用する。

## 8-1. API URL

APIのURLは以下の形式とする。

```text
/api/リソース名
```

リソース名は複数形の英単語を使用する。

| 機能 | API URL |
|---|---|
| 認証 | `/api/auth` |
| 企業 | `/api/companies` |
| 応募・選考 | `/api/applications` |
| 選考メモ | `/api/memos` |
| 学生 | `/api/students` |
| 教員ダッシュボード | `/api/teacher/dashboard` |
| 指導記録 | `/api/guidance-records` |
| クラス | `/api/classes` |

## 8-2. HTTPメソッド

| メソッド | 用途 |
|---|---|
| GET | データ取得 |
| POST | 新規登録・処理実行 |
| PUT | データ全体の更新 |
| PATCH | データの一部更新 |
| DELETE | データ削除 |

例：

```text
GET    /api/companies
GET    /api/companies/1
POST   /api/companies
PATCH  /api/companies/1
DELETE /api/companies/1
```

URLに `get` や `create` などの処理名を付けない。

## 8-3. パラメータの受け取り方

| 受け取り方法 | 使用場面 | 例 |
|---|---|---|
| Path Parameter | 対象IDの指定 | `/api/companies/1` |
| Query Parameter | 検索・絞り込み・ページング | `?keyword=IT` |
| JSON Body | 登録・更新 | 企業情報 |
| Form Data | ファイルアップロード | 画像・添付ファイル |

### Path Parameter

```text
GET /api/companies/1
```

Python：

```python
@router.get("/{company_id}")
def get_company(company_id: int):
    ...
```

### Query Parameter

```text
GET /api/companies?keyword=IT&limit=20
```

Python：

```python
@router.get("")
def get_companies(
    keyword: str | None = None,
    limit: int = 20
):
    ...
```

### JSON Body

送信データ：

```json
{
    "company_name": "株式会社サンプル",
    "industry": "IT",
    "job_type": "システムエンジニア"
}
```

Python：

```python
from pydantic import BaseModel


class CompanyCreate(BaseModel):
    company_name: str
    industry: str | None = None
    job_type: str | None = None
```

Router：

```python
@router.post("")
def create_company(company: CompanyCreate):
    ...
```

**注意：** JSON Bodyの項目名とPydantic Schemaの項目名は完全に一致させる。

## 8-4. API共通レスポンス形式

すべてのAPIは、原則として以下の形式でレスポンスを返す。

成功時：

```json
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

```json
{
    "success": false,
    "message": "企業情報の取得に失敗しました。",
    "data": null
}
```

### 共通項目

| キー | 型 | 内容 |
|---|---|---|
| `success` | boolean | 成功・失敗 |
| `message` | string | 処理結果の説明 |
| `data` | object / array / null | 実際のデータ |

- 成功時は `success: true`。
- 失敗時は `success: false`。
- 一覧データは `data` の中に配列として格納する。
- データがない場合は空配列 `[]` または `null` を仕様に従って使用する。
- APIごとに独自のトップレベル構造を作らない。

## 8-5. HTTPステータスコード

| コード | 内容 |
|---|---|
| 200 | 取得・更新・削除成功 |
| 201 | 新規登録成功 |
| 400 | リクエスト不正 |
| 401 | 未認証 |
| 403 | 権限不足 |
| 404 | 対象データなし |
| 409 | 重複・競合 |
| 422 | 入力値検証エラー |
| 500 | サーバー内部エラー |

共通レスポンス本文を返す場合は、原則として200または201を使用する。

204を使用する場合は本文を返さないため、フロントエンド側でJSONを解析しないようにする。特別な理由がなければ、削除APIも200で共通レスポンスを返す。

## 8-6. 日付・数値・NULLの形式

| データ | 形式 | 例 |
|---|---|---|
| 日付 | `YYYY-MM-DD` | `2026-12-10` |
| 日時 | ISO 8601 | `2026-12-10T10:30:00+09:00` |
| ID | integer | `1` |
| 金額・割合 | number | `75.5` |
| 真偽値 | boolean | `true` |
| 未設定 | null | `null` |

日付を文字列のまま曖昧に扱わず、API仕様書でデータ型を明記する。

---

# 9. フロントエンドのAPI通信ルール

## 9-1. 共通API通信ファイル

API通信は以下のファイルにまとめる。

```text
frontend/js/api.js
```

画面ごとに `fetch()` のエラー処理やレスポンス解析を独自実装しない。

## 9-2. API通信の共通処理例

```javascript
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

※ 上記は共通処理の設計例。現在の `api.js` は未作成のため、実装時にFastAPIのエラー形式や認証方式と合わせて確定する。

## 9-3. API利用例

企業一覧取得：

```javascript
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

企業登録：

```javascript
async function saveCompany() {
    const companyData = {
        company_name: document
            .getElementById("company-name").value,
        industry: document
            .getElementById("industry").value
    };

    try {
        await apiPost("/companies", companyData);

        alert("企業を登録しました。");

        await fetchCompanies();

    } catch (error) {
        console.error("企業登録エラー:", error);
        showErrorMessage(error.message);
    }
}
```

## 9-4. API通信時の注意事項

- API URLは `/api/` から始める。
- JSONを送るときは `Content-Type: application/json` を指定する。
- JSONを受け取るときは `Accept: application/json` を指定する。
- `credentials: "same-origin"` を基本とする。
- `response.ok` と `success` の両方を確認する。
- 通信中はボタンを無効化し、二重送信を防ぐ。
- エラーは画面上で分かりやすく表示する。
- APIから取得した文字列をHTMLとして直接挿入しない。
- API通信は共通処理を利用する。
- 204レスポンスなど本文がない場合はJSON解析を行わない。

---

# 10. バックエンドの共通設計

バックエンドは以下の役割分担を守る。

## 10-1. Router

配置先：

```text
backend/app/routers/
```

役割：

- API URLの定義
- HTTPメソッドの定義
- Path・Query・Bodyの受け取り
- Schemaによる入力検証
- Serviceの呼び出し
- HTTPステータスコードの設定
- 共通レスポンスの返却

Routerに複雑なDB処理や業務ロジックを直接記述しない。

## 10-2. Service

配置先：

```text
backend/app/services/
```

役割：

- 業務ロジック
- DBへの登録・取得・更新・削除
- データの整合性確認
- 複数テーブルにまたがる処理
- 権限に関する業務上の判定

## 10-3. Model

配置先：

```text
backend/app/models/
```

役割：

- DBテーブル定義
- カラム定義
- 主キー・外部キー
- リレーション
- DB制約

Modelのクラス名はPascalCase、カラム名はsnake_caseとする。

例：

```python
class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False)
```

## 10-4. Schema

配置先：

```text
backend/app/schemas/
```

役割：

- API入力データの検証
- API出力データの定義
- データ型の統一
- 必須・任意項目の定義

例：

```python
from pydantic import BaseModel, ConfigDict


class CompanyCreate(BaseModel):
    company_name: str
    industry: str | None = None


class CompanyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company_name: str
    industry: str | None = None
```

## 10-5. main.py

`backend/app/main.py` はFastAPI本体と共通設定を管理する。

役割：

- FastAPIインスタンスの作成
- Router登録
- 静的ファイル配信
- 共通例外処理の登録
- API稼働確認

各機能の担当者が無断で編集しない。Routerの登録は共通管理者が行うことを基本とする。

---

# 11. APIエラー処理の共通化

FastAPIでは、入力値の検証に失敗すると標準形式の422エラーが返る。

そのままでは共通レスポンス形式と一致しないため、共通例外ハンドラーを用意する。

## 11-1. 入力エラー

例：

```json
{
    "success": false,
    "message": "入力内容に誤りがあります。",
    "data": {
        "errors": [
            {
                "field": "company_name",
                "message": "この項目は必須です。"
            }
        ]
    }
}
```

## 11-2. その他のエラー

- 401：ログインしていない
- 403：操作する権限がない
- 404：対象データが存在しない
- 409：重複登録・状態競合
- 422：入力値が不正
- 500：予期しないサーバーエラー

## 11-3. エラー処理のルール

- 内部エラーの詳細を画面に表示しない。
- DB接続情報・パスワードをレスポンスに含めない。
- 詳細なエラーはサーバーログに記録する。
- フロントエンドには共通のJSON形式で返す。
- エラー時もHTTPステータスコードを正しく設定する。

---

# 12. データベース共通ルール

## 12-1. DB接続

既存の以下のファイルを使用する。

```text
backend/app/database/connection.py
backend/app/database/session.py
```

機能ごとにEngineやSessionLocalを作成しない。

## 12-2. DBセッション

Routerでは以下のように使用する。

```python
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db


@router.get("")
def get_data(db: Session = Depends(get_db)):
    ...
```

DBセッションの生成・終了は共通処理に任せる。

## 12-3. Modelの共通Base

すべてのModelは既存の `Base` を使用する。

```python
from app.database.connection import Base
```

各機能で独自の `declarative_base()` を作成しない。

## 12-4. DB設計のルール

- テーブル名は複数形のsnake_case。
- カラム名はsnake_case。
- 主キーは原則 `id`。
- 外部キーは `参照先テーブル名_id`。
- 日付はDATE、日時はDATETIME等、用途に合った型を使用する。
- パスワードはハッシュ化して保存する。
- DBの変更はSQLファイルに記録する。
- 既存データを削除する変更は事前にチーム内で確認する。
- DB変更後は関連機能の動作を確認する。

## 12-5. SQLファイル

配置先：

```text
sql/
```

SQLファイルは連番と内容が分かる名前を付ける。

例：

```text
001_create_users.sql
002_create_companies.sql
003_create_applications.sql
004_create_memos.sql
```

既存DBを破壊するDROP・再作成SQLを通常の更新SQLに混在させない。

---

# 13. 認証・権限管理

JSMでは学生と教員で利用できる機能が異なるため、認証と権限管理をバックエンド側で実施する。

## 13-1. ロール

| ロール | 主な利用機能 |
|---|---|
| student | 自分の企業・応募・選考メモの管理 |
| teacher | 担当クラスの学生情報・進捗・指導記録の管理 |

## 13-2. 認証ルール

- ログイン状態はサーバー側で管理する。
- 未認証ユーザーは保護対象APIを利用できない。
- 学生は自分のデータだけを操作できる。
- 教員は担当クラスの学生データだけを操作できる。
- 画面から送信されたuser_idやroleを無条件に信用しない。
- パスワードを平文保存しない。
- 認証情報をlocalStorageに保存しない。

## 13-3. セッション・CSRF

認証方式はFastAPI側の共通仕様として実装前に確定する。

Cookieベースのセッション認証を採用する場合は、以下を実施する。

- CookieのHttpOnly設定
- Secure設定（HTTPS環境）
- SameSite設定
- CSRF対策
- ログイン時のセッション再生成
- ログアウト時のセッション破棄

認証・CSRFの共通処理は機能担当者が独自実装せず、共通管理者が管理する。

---

# 14. API仕様書の記載方法

APIを実装する前に、以下の項目を必ず決定する。

| 項目 | 記載内容 |
|---|---|
| 機能名 | 対象機能 |
| API URL | 接続先 |
| HTTPメソッド | GET / POST / PUT / PATCH / DELETE |
| 認証 | 必要・不要 |
| 権限 | student / teacher |
| Path | URLに含めるパラメータ |
| Query | 検索・絞り込み条件 |
| Request Body | 送信データ |
| Response | 返却データ |
| HTTPステータス | 成功・失敗コード |
| エラー | 想定されるエラー |
| 担当者 | フロント・バック担当 |

## 14-1. 企業登録APIの仕様例

| 項目 | 内容 |
|---|---|
| 機能 | 企業登録 |
| URL | `/api/companies` |
| メソッド | POST |
| 認証 | 必要 |
| 権限 | student |
| Content-Type | application/json |
| 成功 | 201 |
| 失敗 | 401 / 403 / 409 / 422 / 500 |

リクエスト：

```json
{
    "company_name": "株式会社サンプル",
    "job_type": "システムエンジニア",
    "status": "document_screening",
    "next_event_date": "2026-12-10"
}
```

レスポンス：

```json
{
    "success": true,
    "message": "企業を登録しました。",
    "data": {
        "id": 1,
        "company_name": "株式会社サンプル",
        "job_type": "システムエンジニア",
        "status": "document_screening",
        "next_event_date": "2026-12-10"
    }
}
```

※ 上記の項目・ステータスコードは仕様の記載例。実際の項目・ステータス値はDB設計と画面仕様を確定してから決定する。

---

# 15. 機能別仕様

## REQ-01：企業・応募・選考管理

### 目的

学生が志望企業を登録し、応募状況や選考状況を管理できるようにする。

### 画面

- 学生マイページ
- 企業・応募一覧
- 企業新規登録モーダル
- 企業編集モーダル

### 使用コンポーネント

| コンポーネント | 用途 |
|---|---|
| `layout-app` | 画面全体 |
| `nav-sidebar` | サイドバー |
| `nav-top-header` | ヘッダー |
| `ui-page-header` | 画面見出し |
| `tbl-student-apps` | 応募企業一覧 |
| `tbl-row-student-app` | 一覧の各行 |
| `ui-status-badge` | 選考ステータス |
| `ui-btn-edit` | 編集操作 |
| `mdl-company-add` | 企業登録 |
| `ui-input-text` | 企業名・志望職種 |
| `ui-select-status` | 選考ステータス |
| `ui-input-date` | 次回選考日 |

### 主な機能

- 企業登録
- 企業一覧表示
- 企業詳細表示
- 企業情報更新
- 企業削除
- 選考状況管理
- 次回選考日の登録・更新

### API候補

| メソッド | URL | 用途 |
|---|---|---|
| GET | `/api/companies` | 企業一覧 |
| GET | `/api/companies/{company_id}` | 企業詳細 |
| POST | `/api/companies` | 企業登録 |
| PATCH | `/api/companies/{company_id}` | 企業更新 |
| DELETE | `/api/companies/{company_id}` | 企業削除 |

応募情報を企業情報と別テーブルに分ける場合は、`/api/applications` を使用する。

### 権限

- 学生は自分の企業・応募情報を操作できる。
- 他の学生の企業情報を取得・変更・削除できない。
- 教員側で必要な情報は教員用APIから取得する。

### DB候補

- `companies`
- `applications`
- `users`

※ 最終的なテーブル分割はDB設計時に決定する。

---

## REQ-02：選考メモ・振り返り

### 目的

学生が選考内容・質問内容・面接の振り返りを記録し、必要に応じてAIアドバイスを確認できるようにする。

### 画面

- 選考メモ一覧
- 選考メモ編集モーダル
- AIアドバイス表示エリア

### 使用コンポーネント

| コンポーネント | 用途 |
|---|---|
| `mdl-memo-edit` | メモ編集モーダル |
| `ui-select-status` | 選考ステータス |
| `ui-input-date` | 次回選考日 |
| `ui-textarea-memo` | 面接メモ |
| `ui-ai-advice-box` | AIアドバイス |
| `ui-modal-footer-actions` | 保存・閉じる |

### 主な機能

- 選考ステータス更新
- 次回選考日更新
- 面接内容・質問内容の記録
- 振り返りメモの保存・編集
- AIアドバイス生成・表示

### API候補

| メソッド | URL | 用途 |
|---|---|---|
| GET | `/api/memos` | メモ一覧 |
| GET | `/api/memos/{memo_id}` | メモ詳細 |
| POST | `/api/memos` | メモ登録 |
| PATCH | `/api/memos/{memo_id}` | メモ更新 |
| DELETE | `/api/memos/{memo_id}` | メモ削除 |
| POST | `/api/memos/{memo_id}/advice` | AIアドバイス生成 |

### DB候補

- `selection_memos`
- `applications`
- `users`

### 注意事項

- メモは本人の応募情報に紐付ける。
- 他の学生のメモを閲覧できない。
- AIアドバイス生成とメモ保存は処理を分ける。
- AIの出力をそのまま確定情報として扱わない。

---

## REQ-03：担任教員ダッシュボード

### 目的

教員が担当クラスの学生の就職活動状況を一覧・集計で確認できるようにする。

### 画面

- 教員ダッシュボード
- クラス選択画面
- 学生進捗一覧

### 使用コンポーネント

| コンポーネント | 用途 |
|---|---|
| `layout-app` | 画面全体 |
| `nav-sidebar` | サイドバー |
| `ui-page-header` | 画面見出し |
| `ui-kpi-card` | 数値サマリー |
| `chart-offer-ratio` | 内定状況グラフ |
| `chart-job-dist` | 志望職種別グラフ |
| `ui-filter-tabs` | 絞り込み |
| `ui-search-bar` | 学生検索 |
| `tbl-teacher-students` | 学生一覧 |
| `ui-alert-badge` | 要フォローバッジ |
| `ui-btn-detail` | 学生詳細表示 |
| `ui-class-card` | クラス選択 |

### 主な機能

- 担当クラスの選択
- クラス人数表示
- 内定獲得者数表示
- 内定率表示
- 要フォロー人数表示
- クラス内定状況グラフ
- 志望職種別分布グラフ
- 学生一覧
- ステータス別絞り込み
- 学生検索
- 学生詳細画面への遷移

### API候補

| メソッド | URL | 用途 |
|---|---|---|
| GET | `/api/teacher/classes` | 担当クラス一覧 |
| GET | `/api/teacher/dashboard` | ダッシュボード集計 |
| GET | `/api/teacher/classes/{class_id}/students` | クラス学生一覧 |
| GET | `/api/teacher/classes/{class_id}/statistics` | クラス集計 |

### DB候補

- `users`
- `students`
- `teachers`
- `classes`
- `class_students`
- `applications`

### 注意事項

- 教員は担当クラス以外の学生情報を取得できない。
- 集計値はDBの情報から算出する。
- 内定率の計算方法・要フォローの判定条件は実装前に決定する。
- グラフはAPIから取得した値を使用し、JavaScriptに固定値を記述しない。

---

## REQ-04：学生詳細・指導記録

### 目的

教員が担当学生の応募・選考状況を確認し、指導内容を記録できるようにする。

### 画面

- 学生詳細モーダル
- 応募企業一覧
- 指導メモ入力欄
- 指導履歴一覧

### 使用コンポーネント

| コンポーネント | 用途 |
|---|---|
| `mdl-student-detail` | 学生詳細 |
| `tbl-detail-apps` | 応募企業一覧 |
| `ui-status-badge` | 選考状況 |
| `ui-inline-memo-form` | 指導内容入力 |
| `ui-memo-history-list` | 指導履歴 |
| `ui-btn-delete` | 削除操作 |

### 主な機能

- 学生情報表示
- 学生の応募企業一覧表示
- 選考状況表示
- 教員指導メモ登録
- 指導メモ履歴表示
- 指導内容の更新・削除（必要な場合）

### API候補

| メソッド | URL | 用途 |
|---|---|---|
| GET | `/api/teacher/students/{student_id}` | 学生詳細 |
| GET | `/api/teacher/students/{student_id}/applications` | 応募状況 |
| GET | `/api/guidance-records` | 指導履歴 |
| POST | `/api/guidance-records` | 指導記録登録 |
| PATCH | `/api/guidance-records/{record_id}` | 指導記録更新 |
| DELETE | `/api/guidance-records/{record_id}` | 指導記録削除 |

### DB候補

- `guidance_records`
- `students`
- `teachers`
- `applications`

### 注意事項

- 指導記録には記録者の教員IDを保存する。
- 教員は担当学生に対する指導記録だけを操作できる。
- 指導記録の登録日時・更新日時を管理する。
- 学生が閲覧できる指導内容と教員専用メモは、必要に応じて区別する。

---

# 16. 認証・ログイン関連機能

### 目的

学生・教員がそれぞれの権限でシステムを利用できるようにする。

### 画面

- ログイン画面
- 初回ログイン画面
- 仮パスワード変更画面
- 教員ログイン後のクラス選択画面

### 使用コンポーネント

| コンポーネント | 用途 |
|---|---|
| `layout-auth` | 認証画面全体 |
| `ui-brand-logo` | JSMロゴ |
| `ui-input-text` | ログイン情報入力 |
| `ui-class-card` | クラス選択 |

### API候補

| メソッド | URL | 用途 |
|---|---|---|
| POST | `/api/auth/login` | ログイン |
| POST | `/api/auth/logout` | ログアウト |
| GET | `/api/auth/me` | ログインユーザー情報 |
| POST | `/api/auth/password` | パスワード変更 |

### 注意事項

- 学生・教員のロールをサーバー側で判定する。
- 初回ログイン時はパスワード変更を要求する。
- 仮パスワードを平文で保存しない。
- 認証失敗時に内部情報を表示しない。

---

# 17. 画面・API・DBの対応関係

機能を実装するときは、画面・API・DBの関係を明確にする。

| 機能 | 画面 | API | DB候補 |
|---|---|---|---|
| REQ-01 | student-home / company-list | companies / applications | companies / applications |
| REQ-02 | memo-edit | memos | selection_memos |
| REQ-03 | teacher-dashboard | teacher/dashboard | classes / applications |
| REQ-04 | student-detail | guidance-records | guidance_records |
| 認証 | login | auth | users |

同じ情報を複数のテーブルに重複保存しない。

APIのレスポンスに含める情報は、画面で必要な項目に限定する。

---

# 18. 機能別担当者の作業範囲

機能ごとに担当者を分ける場合、担当者は自分の機能の画面・API・DB仕様を把握する。

## 18-1. 担当者の作業

1. 担当機能の仕様確認
2. モックの画面要素確認
3. コンポーネント名確認
4. API仕様決定
5. DB関連確認
6. バックエンド実装
7. API単体テスト
8. フロントエンド実装
9. API接続
10. 結合テスト
11. Pull Request作成

## 18-2. 変更してよいファイル

原則として担当機能のファイルを変更する。

例：企業管理担当

```text
backend/app/
├── routers/companies.py
├── services/company_service.py
├── models/company.py
└── schemas/company.py

frontend/
├── pages/company-list.html
├── css/pages/company-list.css
└── js/pages/company-list.js
```

## 18-3. 共通管理するファイル

以下は複数機能に影響するため、変更前にチーム内で確認する。

| ファイル | 理由 |
|---|---|
| `backend/app/main.py` | Router・静的ファイル登録 |
| `backend/app/database/connection.py` | DB接続 |
| `backend/app/database/session.py` | DBセッション |
| `frontend/js/api.js` | 全画面のAPI通信 |
| `frontend/js/common.js` | 全画面共通処理 |
| `frontend/css/common.css` | 共通デザイン |
| `frontend/js/components.js` | 共通コンポーネント処理 |
| `requirements.txt` | ライブラリ |
| `.env.example` | 環境変数 |
| `sql/` 内の共通テーブル定義 | DB構造 |

共通ファイルの変更が必要な場合は、変更理由・影響範囲・修正内容を共有してから実施する。

---

# 19. 機能開発の標準手順

すべての機能は以下の順番で開発する。

## STEP 1：仕様確認

- 画面の目的を確認する。
- モックにある表示要素を確認する。
- 必要な操作を整理する。
- コンポーネント名を確認する。
- 他機能との関連を確認する。

## STEP 2：API仕様決定

フロントエンド担当者とバックエンド担当者で以下を決める。

- API URL
- HTTPメソッド
- Path・Queryパラメータ
- Request Body
- Response
- HTTPステータス
- エラー形式
- 認証・権限

**API仕様が決まる前に、フロントとバックを別々に実装しない。**

## STEP 3：DB設計

- 必要なテーブルを確認する。
- カラム名・データ型を決める。
- 主キー・外部キーを決める。
- 他機能との関連を確認する。
- 既存テーブルとの重複を防ぐ。

## STEP 4：バックエンド実装

以下の順番で実装する。

1. Model
2. Schema
3. Service
4. Router
5. main.pyへの登録

※ main.pyへの登録は共通管理者が行うことを基本とする。

## STEP 5：API単体テスト

Swagger UIでAPIを確認する。

```text
http://127.0.0.1:8000/docs
```

確認する項目：

- 正常なデータ取得
- 正常な登録・更新・削除
- 必須項目がない場合
- データ型が違う場合
- 存在しないIDを指定した場合
- 未認証の場合
- 権限がない場合
- DB接続エラーの場合

## STEP 6：フロントエンド実装

以下の順番で実装する。

1. HTML
2. CSS
3. JavaScript
4. 共通コンポーネントの利用

モックのコンポーネント名を使用し、共通部品を再利用する。

## STEP 7：API接続

- API URLを確認する。
- HTTPメソッドを確認する。
- JSONのキー名を確認する。
- データ型を確認する。
- レスポンス形式を確認する。
- エラー時の表示を確認する。

## STEP 8：結合テスト

- 画面から登録してDBに保存されることを確認する。
- DBの情報が画面に表示されることを確認する。
- 更新内容が正しく反映されることを確認する。
- 削除後に一覧から消えることを確認する。
- 他機能に影響がないことを確認する。

## STEP 9：Pull Request

- 変更ファイルを確認する。
- 不要な変更がないか確認する。
- `.env` などの秘密情報が含まれていないか確認する。
- Pull Requestを作成する。
- レビューを受けてからmainに取り込む。

---

# 20. フロントエンド・バックエンドの接続確認項目

機能を完了とする前に、以下を確認する。

- [ ] API URLが一致している
- [ ] HTTPメソッドが一致している
- [ ] Path Parameterが一致している
- [ ] Query Parameterが一致している
- [ ] JSONのキー名が一致している
- [ ] JSONのデータ型が一致している
- [ ] 必須・任意項目が一致している
- [ ] Content-Typeが一致している
- [ ] レスポンスのキー名が一致している
- [ ] `success` の判定ができている
- [ ] `data` の構造が一致している
- [ ] HTTPステータスコードが正しい
- [ ] エラー時の表示ができている
- [ ] 認証・権限が正しく機能する
- [ ] DBの登録・取得・更新・削除が正常に動作する
- [ ] 二重送信を防止できている

## 20-1. ブラウザでの確認

開発者ツールの以下を確認する。

| タブ | 確認内容 |
|---|---|
| Console | JavaScriptエラー |
| Network | API URL・メソッド・ステータス |
| Network Request | 送信したJSON |
| Network Response | 返却されたJSON |

バックエンド側ではUvicornのターミナルログを確認する。

---

# 21. GitHub運用ルール

## 21-1. ブランチ

mainブランチに直接開発内容をpushしない。

機能ごとに作業ブランチを作成する。

例：

```text
main
├── feature/auth
├── feature/company
├── feature/application
├── feature/memo
├── feature/teacher-dashboard
└── feature/guidance
```

## 21-2. 開発開始時

```bash
git fetch origin
git switch 自分のブランチ名
git merge origin/main
```

## 21-3. 変更の保存

```bash
git status
git add .
git commit -m "変更内容"
```

## 21-4. GitHubへの送信

初回：

```bash
git push -u origin 自分のブランチ名
```

2回目以降：

```bash
git push
```

## 21-5. Pull Request

- 作業ブランチからmainに向けて作成する。
- 変更内容を説明する。
- 影響する画面・API・DBを記載する。
- 共通ファイルの変更がある場合は明記する。
- レビュー後にmainへ取り込む。

---

# 22. 機能完了条件

各機能は、画面が表示できるだけでは完了としない。

以下をすべて満たした場合に完了とする。

- [ ] 仕様が確定している
- [ ] モックの表示要素と一致している
- [ ] コンポーネント命名規則に従っている
- [ ] API仕様が共有されている
- [ ] DBとの整合性が取れている
- [ ] Model・Schema・Service・Routerが分離されている
- [ ] HTML・CSS・JavaScriptの命名規則に従っている
- [ ] API通信が正常に行われる
- [ ] DBへの登録・取得・更新・削除が正常に動作する
- [ ] 入力エラー・通信エラーに対応している
- [ ] 認証・権限の確認ができている
- [ ] ブラウザConsoleに重大なエラーがない
- [ ] 他機能への影響を確認している
- [ ] Pull Requestを作成している

---

# 23. 共通仕様の変更ルール

以下の変更は複数機能に影響するため、チーム内で合意を取る。

- コンポーネント命名規則
- 共通コンポーネント
- API共通レスポンス形式
- JSONキー命名規則
- DB接続方法
- 認証・権限管理
- 共通CSS・JavaScript
- ディレクトリ構成
- テーブル構造

変更が決まった場合は、items.mdを更新し、全担当者へ共有する。

---

# 24. 最重要ルール

1. 機能ごとに担当を分けても、共通ルールは全員で統一する。
2. モックに定義されたコンポーネント名を使用する。
3. JavaScriptはcamelCase、Python・DB・JSONはsnake_caseに統一する。
4. API仕様は実装前にフロント・バック双方で決める。
5. JSONのキー名・データ型を勝手に変更しない。
6. API共通レスポンス形式を守る。
7. DB接続処理を機能ごとに独自作成しない。
8. 共通ファイルを変更するときは事前に相談する。
9. API単体テストを行ってからフロントエンドと接続する。
10. mainブランチへ直接pushしない。
11. 機能単位で動作確認してからPull Requestを作成する。
12. 仕様変更が発生した場合はitems.mdも更新する。