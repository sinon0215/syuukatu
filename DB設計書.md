# JSMシステム データベース設計書

## 1. 概要

### 1.1 システム概要

JSMシステム（Job Support Management）は、生徒の就職活動状況を管理し、担任教員がクラス単位で生徒の状況を確認・指導するためのWebシステムである。

生徒は応募企業、選考状況、選考予定、振り返りなどを記録する。教員は担当クラスの生徒情報や活動状況を確認し、指導記録を登録する。

### 1.2 データベース基本情報

| 項目        | 内容                         |
| --------- | -------------------------- |
| データベース名   | jsmsystem                  |
| DBMS      | MariaDB                    |
| ストレージエンジン | InnoDB                     |
| 文字コード     | utf8mb4                    |
| 照合順序      | utf8mb4_unicode_ci         |
| 接続方式      | SQLAlchemy + PyMySQL       |
| 接続設定ファイル  | app/database/connection.py |
| 物理テーブル数   | 10                         |
| ビュー数      | 1                          |
| 用途        | 就職活動支援・授業デモ                |

### 1.3 データベースの構成

本データベースは、以下の10テーブルと1ビューで構成する。

- ユーザー・クラス管理：3テーブル
- 企業・応募管理：2テーブル
- 選考・振り返り管理：2テーブル
- 指導・活動履歴管理：2テーブル
- 認証管理：1テーブル
- 集計・表示：1ビュー

---

## 2. テーブル一覧

| No. | テーブル名                 | 論理名     | 内容                   |
| --: | --------------------- | ------- | -------------------- |
|   1 | classes               | クラス     | 学年・クラス情報を管理          |
|   2 | users                 | ユーザー    | 管理者・教員・学生のアカウントを管理   |
|   3 | teacher_classes       | 教員担当クラス | 教員と担当クラスの関係を管理       |
|   4 | companies             | 企業      | 応募先企業の情報を管理          |
|   5 | applications          | 応募      | 学生ごとの応募企業・選考状況を管理    |
|   6 | selection_events      | 選考イベント  | 面接・試験・説明会・締切などの日程を管理 |
|   7 | selection_memos       | 選考メモ    | 選考内容・振り返り・次回の行動を管理   |
|   8 | guidance_records      | 指導記録    | 教員が学生に行った指導内容を管理     |
|   9 | student_activity_logs | 学生活動履歴  | 学生が行った就職活動関連の操作履歴を管理 |
|  10 | auth_sessions         | 認証セッション | ログインセッションを管理         |

### ビュー一覧

| ビュー名                 | 論理名       | 内容                             |
| -------------------- | --------- | ------------------------------ |
| vw_student_follow_up | 要フォロー学生一覧 | 学生の最終活動日時と未活動日数を集計し、要フォロー対象を判定 |

---

## 3. ER図・テーブル間の関連

### 3.1 テーブル関連図

```text
classes
   │
   ├────────────── users
   │                  │
   │                  ├──────── teacher_classes ─────── classes
   │                  │
   │                  ├──────── applications ───────── companies
   │                  │              │
   │                  │              ├──────── selection_events
   │                  │              │
   │                  │              └──────── selection_memos
   │                  │
   │                  ├──────── selection_memos
   │                  │
   │                  ├──────── guidance_records
   │                  │
   │                  ├──────── student_activity_logs
   │                  │
   │                  ├──────── auth_sessions
   │                  │
   │                  └──────── companies（登録者）
   │
   └──────── vw_student_follow_up
                 ↑
         users / student_activity_logs
```

※ `users` は学生・教員・管理者を共通管理するテーブルである。上図は主要な関連を示した概念図であり、すべての外部キーを網羅した厳密なER図ではない。

### 3.2 リレーション一覧

| 親テーブル            | 子テーブル                 | 外部キー                                | 関係        | 親削除時     |
| ---------------- | --------------------- | ----------------------------------- | --------- | -------- |
| classes          | users                 | users.class_id                      | 1対多       | SET NULL |
| users            | users                 | users.created_by_user_id            | 1対多（自己参照） | SET NULL |
| users            | teacher_classes       | teacher_classes.teacher_id          | 1対多       | CASCADE  |
| classes          | teacher_classes       | teacher_classes.class_id            | 1対多       | CASCADE  |
| users            | companies             | companies.created_by                | 1対多       | SET NULL |
| users            | applications          | applications.student_id             | 1対多       | CASCADE  |
| companies        | applications          | applications.company_id             | 1対多       | RESTRICT |
| applications     | selection_events      | selection_events.application_id     | 1対多       | CASCADE  |
| applications     | selection_memos       | selection_memos.application_id      | 1対多       | CASCADE  |
| selection_events | selection_memos       | selection_memos.event_id            | 1対多       | SET NULL |
| users            | selection_memos       | selection_memos.student_id          | 1対多       | CASCADE  |
| users            | guidance_records      | guidance_records.student_id         | 1対多       | CASCADE  |
| users            | guidance_records      | guidance_records.teacher_id         | 1対多       | RESTRICT |
| users            | student_activity_logs | student_activity_logs.student_id    | 1対多       | CASCADE  |
| users            | student_activity_logs | student_activity_logs.actor_user_id | 1対多       | RESTRICT |
| users            | auth_sessions         | auth_sessions.user_id               | 1対多       | CASCADE  |

### 3.3 削除時の動作

| 動作       | 説明                              |
| -------- | ------------------------------- |
| CASCADE  | 親レコードの削除に伴い、関連する子レコードも削除する      |
| SET NULL | 親レコードを削除した場合、子レコードの外部キーをNULLにする |
| RESTRICT | 関連する子レコードが存在する場合、親レコードの削除を制限する  |

※ データベースの外部キー制約によって削除時の動作を制御する。アプリケーション側の削除処理でも、利用者の権限と削除対象を確認する。

---

## 4. テーブル定義

### 4.1 classes（クラス）

学年・クラス情報を管理するテーブル。

| カラム名        | 論理名   | データ型              | NULL | キー・制約 | 備考       |
| ----------- | ----- | ----------------- | ---- | ----- | -------- |
| id          | クラスID | INT UNSIGNED      | ×    | PK    | 自動採番     |
| class_name  | クラス名  | VARCHAR(100)      | ×    |       | クラスの名称   |
| school_year | 学年    | SMALLINT UNSIGNED | ×    |       | 学年       |
| created_at  | 作成日時  | DATETIME          | ×    |       | 初期値：現在日時 |
| updated_at  | 更新日時  | DATETIME          | ×    |       | 更新時に自動更新 |

**制約・インデックス**

- 主キー：`id`
- UNIQUE：`school_year` + `class_name`
- 同じ学年に同じクラス名を重複登録できない。

### 4.2 users（ユーザー）

管理者・教員・学生のアカウント情報を一元管理するテーブル。

| カラム名                 | 論理名          | データ型         | NULL | キー・制約  | 備考                                |
| -------------------- | ------------ | ------------ | ---- | ------ | --------------------------------- |
| id                   | ユーザーID       | INT UNSIGNED | ×    | PK     | 自動採番                              |
| class_id             | クラスID        | INT UNSIGNED | ○    | FK     | classes.id                        |
| login_id             | ログインID       | VARCHAR(100) | ×    | UNIQUE | ログイン時に使用                          |
| email                | メールアドレス      | VARCHAR(255) | ○    | UNIQUE | NULL可                             |
| password_hash        | パスワードハッシュ    | VARCHAR(255) | ×    |        | Argon2idなどのハッシュ                   |
| full_name            | 氏名           | VARCHAR(100) | ×    |        | ユーザーの氏名                           |
| role                 | 権限           | ENUM         | ×    |        | administrator / student / teacher |
| account_status       | アカウント状態      | ENUM         | ×    |        | active / inactive                 |
| must_change_password | 初回パスワード変更フラグ | TINYINT(1)   | ×    |        | 初期値：0                             |
| created_by_user_id   | 作成者ユーザーID    | INT UNSIGNED | ○    | FK     | users.id（自己参照）                    |
| created_at           | 作成日時         | DATETIME     | ×    |        | 初期値：現在日時                          |
| updated_at           | 更新日時         | DATETIME     | ×    |        | 更新時に自動更新                          |

**制約・インデックス**

- 主キー：`id`
- UNIQUE：`login_id`
- UNIQUE：`email`
- 外部キー：`class_id` → `classes.id`
- 外部キー：`created_by_user_id` → `users.id`
- インデックス：`class_id` + `role` + `account_status`
- インデックス：`created_by_user_id`

**補足**

- 管理者・教員・学生を `role` で区別する。
- 学生は所属クラスを `class_id` で管理する。
- 教員の担当クラスは `teacher_classes` で管理する。
- 管理者が作成したアカウントなど、アカウント作成者を `created_by_user_id` で記録する。
- 初回パスワード変更が必要な場合は `must_change_password = 1` とする。
- パスワードは平文で保存しない。

### 4.3 teacher_classes（教員担当クラス）

教員と担当クラスの対応関係を管理する中間テーブル。

| カラム名       | 論理名   | データ型         | NULL | キー・制約 | 備考         |
| ---------- | ----- | ------------ | ---- | ----- | ---------- |
| id         | 紐付けID | INT UNSIGNED | ×    | PK    | 自動採番       |
| teacher_id | 教員ID  | INT UNSIGNED | ×    | FK    | users.id   |
| class_id   | クラスID | INT UNSIGNED | ×    | FK    | classes.id |
| created_at | 作成日時  | DATETIME     | ×    |       | 初期値：現在日時   |

**制約・インデックス**

- 主キー：`id`
- UNIQUE：`teacher_id` + `class_id`
- インデックス：`class_id`
- 外部キー：`teacher_id` → `users.id`
- 外部キー：`class_id` → `classes.id`

**補足**

教員1人が複数のクラスを担当できる。また、同じクラスに複数の教員を割り当てられる。

同一教員と同一クラスの組み合わせは重複登録できない。

### 4.4 companies（企業）

応募先企業の基本情報を管理するマスタテーブル。

| カラム名         | 論理名    | データ型         | NULL | キー・制約 | 備考       |
| ------------ | ------ | ------------ | ---- | ----- | -------- |
| id           | 企業ID   | INT UNSIGNED | ×    | PK    | 自動採番     |
| company_name | 企業名    | VARCHAR(200) | ×    |       | 企業名称     |
| industry     | 業種     | VARCHAR(100) | ○    |       | 業種       |
| location     | 所在地    | VARCHAR(255) | ○    |       | 企業所在地    |
| website      | Webサイト | VARCHAR(500) | ○    |       | 企業URL    |
| description  | 企業説明   | TEXT         | ○    |       | 企業の説明    |
| created_by   | 登録者ID  | INT UNSIGNED | ○    | FK    | users.id |
| created_at   | 作成日時   | DATETIME     | ×    |       | 初期値：現在日時 |
| updated_at   | 更新日時   | DATETIME     | ×    |       | 更新時に自動更新 |

**制約・インデックス**

- 主キー：`id`
- インデックス：`company_name`
- 外部キー：`created_by` → `users.id`
- 登録者が削除された場合、`created_by` はNULLになる。

**補足**

企業情報を応募情報から独立させることで、複数の学生が同じ企業に応募した場合も企業情報を一元管理できる。

### 4.5 applications（応募）

学生ごとの応募企業と選考状況を管理するテーブル。

| カラム名          | 論理名     | データ型         | NULL | キー・制約 | 備考             |
| ------------- | ------- | ------------ | ---- | ----- | -------------- |
| id            | 応募ID    | INT UNSIGNED | ×    | PK    | 自動採番           |
| student_id    | 学生ID    | INT UNSIGNED | ×    | FK    | users.id       |
| company_id    | 企業ID    | INT UNSIGNED | ×    | FK    | companies.id   |
| position_name | 応募職種    | VARCHAR(150) | ○    |       | 応募する職種         |
| status        | 選考ステータス | ENUM         | ×    |       | 初期値：interested |
| applied_at    | 応募日     | DATE         | ○    |       | 実際の応募日         |
| notes         | 応募メモ    | TEXT         | ○    |       | 応募に関するメモ       |
| created_at    | 作成日時    | DATETIME     | ×    |       | 初期値：現在日時       |
| updated_at    | 更新日時    | DATETIME     | ×    |       | 更新時に自動更新       |

**status の定義**

| 値                  | 意味    |
| ------------------ | ----- |
| interested         | 応募検討中 |
| applied            | 応募済み  |
| document_screening | 書類選考  |
| aptitude_test      | 適性検査  |
| first_interview    | 一次面接  |
| second_interview   | 二次面接  |
| final_interview    | 最終面接  |
| offered            | 内定    |
| rejected           | 不合格   |
| withdrawn          | 辞退    |

**制約・インデックス**

- 主キー：`id`
- インデックス：`student_id` + `status`
- インデックス：`company_id`
- 外部キー：`student_id` → `users.id`
- 外部キー：`company_id` → `companies.id`
- 学生が削除された場合、関連する応募情報も削除する。
- 企業が応募情報から参照されている場合、その企業の削除を制限する。

### 4.6 selection_events（選考イベント）

説明会・書類提出期限・適性検査・面接などの予定を管理するテーブル。

| カラム名                    | 論理名     | データ型         | NULL | キー・制約 | 備考              |
| ----------------------- | ------- | ------------ | ---- | ----- | --------------- |
| id                      | イベントID  | INT UNSIGNED | ×    | PK    | 自動採番            |
| application_id          | 応募ID    | INT UNSIGNED | ×    | FK    | applications.id |
| event_type              | イベント種別  | ENUM         | ×    |       | 下記参照            |
| title                   | イベント名   | VARCHAR(200) | ×    |       | 予定の名称           |
| scheduled_at            | 開始日時    | DATETIME     | ×    |       | 予定日時            |
| end_at                  | 終了日時    | DATETIME     | ○    |       | 終了予定日時          |
| location                | 場所      | VARCHAR(255) | ○    |       | 会場・オンライン等       |
| event_notes             | イベント備考  | TEXT         | ○    |       | 補足情報            |
| reminder_minutes_before | 通知時間（分） | INT UNSIGNED | ×    |       | 初期値：60分前        |
| status                  | イベント状態  | ENUM         | ×    |       | 初期値：scheduled   |
| created_at              | 作成日時    | DATETIME     | ×    |       | 初期値：現在日時        |
| updated_at              | 更新日時    | DATETIME     | ×    |       | 更新時に自動更新        |

**event_type の定義**

| 値                 | 意味     |
| ----------------- | ------ |
| company_session   | 会社説明会  |
| document_deadline | 書類提出期限 |
| aptitude_test     | 適性検査   |
| interview         | 面接     |
| other             | その他    |

**status の定義**

| 値         | 意味    |
| --------- | ----- |
| scheduled | 予定    |
| completed | 完了    |
| cancelled | キャンセル |

**制約・インデックス**

- 主キー：`id`
- インデックス：`scheduled_at` + `status`
- インデックス：`application_id`
- 外部キー：`application_id` → `applications.id`
- 応募情報が削除された場合、関連するイベントも削除する。

### 4.7 selection_memos（選考メモ）

学生が選考内容や振り返り、次回の行動を記録するテーブル。

| カラム名           | 論理名    | データ型         | NULL | キー・制約 | 備考                  |
| -------------- | ------ | ------------ | ---- | ----- | ------------------- |
| id             | メモID   | INT UNSIGNED | ×    | PK    | 自動採番                |
| application_id | 応募ID   | INT UNSIGNED | ×    | FK    | applications.id     |
| event_id       | イベントID | INT UNSIGNED | ○    | FK    | selection_events.id |
| student_id     | 学生ID   | INT UNSIGNED | ×    | FK    | users.id            |
| memo_content   | メモ内容   | TEXT         | ○    |       | 選考時の記録              |
| reflection     | 振り返り   | TEXT         | ○    |       | 選考後の反省・感想           |
| next_action    | 次回の行動  | TEXT         | ○    |       | 次に取り組む内容            |
| created_at     | 作成日時   | DATETIME     | ×    |       | 初期値：現在日時            |
| updated_at     | 更新日時   | DATETIME     | ×    |       | 更新時に自動更新            |

**制約・インデックス**

- 主キー：`id`
- インデックス：`student_id` + `created_at`
- インデックス：`application_id`
- インデックス：`event_id`
- 外部キー：`application_id` → `applications.id`
- 外部キー：`event_id` → `selection_events.id`
- 外部キー：`student_id` → `users.id`
- 応募情報または学生が削除された場合、関連メモも削除する。
- 選考イベントが削除された場合、`event_id` はNULLになる。

### 4.8 guidance_records（指導記録）

教員が学生に対して行った指導内容とフォローアップ情報を管理するテーブル。

| カラム名               | 論理名    | データ型         | NULL | キー・制約 | 備考       |
| ------------------ | ------ | ------------ | ---- | ----- | -------- |
| id                 | 指導記録ID | INT UNSIGNED | ×    | PK    | 自動採番     |
| student_id         | 学生ID   | INT UNSIGNED | ×    | FK    | users.id |
| teacher_id         | 教員ID   | INT UNSIGNED | ×    | FK    | users.id |
| guidance_content   | 指導内容   | TEXT         | ×    |       | 指導した内容   |
| follow_up_required | フォロー要否 | TINYINT(1)   | ×    |       | 初期値：0    |
| follow_up_due_at   | フォロー期限 | DATETIME     | ○    |       | フォロー予定日時 |
| guidance_date      | 指導日時   | DATETIME     | ×    |       | 初期値：現在日時 |
| created_at         | 作成日時   | DATETIME     | ×    |       | 初期値：現在日時 |
| updated_at         | 更新日時   | DATETIME     | ×    |       | 更新時に自動更新 |

**制約・インデックス**

- 主キー：`id`
- インデックス：`student_id` + `guidance_date`
- インデックス：`teacher_id`
- インデックス：`follow_up_required` + `follow_up_due_at`
- 外部キー：`student_id` → `users.id`
- 外部キー：`teacher_id` → `users.id`
- 対象学生が削除された場合、関連指導記録も削除する。
- 指導した教員が他の記録から参照されている場合、その教員の削除を制限する。

### 4.9 student_activity_logs（学生活動履歴）

学生自身が行った就職活動関連のデータ更新履歴を管理するテーブル。

| カラム名            | 論理名      | データ型            | NULL | キー・制約 | 備考            |
| --------------- | -------- | --------------- | ---- | ----- | ------------- |
| id              | 活動履歴ID   | BIGINT UNSIGNED | ×    | PK    | 自動採番          |
| student_id      | 学生ID     | INT UNSIGNED    | ×    | FK    | users.id      |
| actor_user_id   | 操作者ID    | INT UNSIGNED    | ×    | FK    | users.id      |
| activity_type   | 活動種別     | ENUM            | ×    |       | 下記参照          |
| reference_id    | 対象レコードID | INT UNSIGNED    | ○    |       | 対象テーブルのレコードID |
| activity_detail | 活動詳細     | VARCHAR(500)    | ○    |       | 操作内容の説明       |
| created_at      | 活動日時     | DATETIME        | ×    |       | 初期値：現在日時      |

**activity_type の定義**

| 値                       | 意味        |
| ----------------------- | --------- |
| application_created     | 応募情報の登録   |
| application_updated     | 応募情報の更新   |
| selection_event_created | 選考イベントの登録 |
| selection_event_updated | 選考イベントの更新 |
| selection_memo_created  | 選考メモの登録   |
| selection_memo_updated  | 選考メモの更新   |

**制約・インデックス**

- 主キー：`id`
- インデックス：`student_id` + `created_at`
- インデックス：`actor_user_id`
- インデックス：`activity_type`
- 外部キー：`student_id` → `users.id`
- 外部キー：`actor_user_id` → `users.id`
- 学生が削除された場合、関連活動履歴も削除する。
- 操作者が他の履歴から参照されている場合、そのユーザーの削除を制限する。

**補足**

`reference_id` は複数のテーブルのレコードを参照するため、データベースの外部キー制約は設定しない。参照先の整合性はアプリケーション側で確認する。

### 4.10 auth_sessions（認証セッション）

ログイン状態をサーバー側で管理するためのテーブル。

| カラム名       | 論理名      | データ型         | NULL | キー・制約  | 備考             |
| ---------- | -------- | ------------ | ---- | ------ | -------------- |
| id         | セッションID  | INT UNSIGNED | ×    | PK     | 自動採番           |
| user_id    | ユーザーID   | INT UNSIGNED | ×    | FK     | users.id       |
| token_hash | トークンハッシュ | CHAR(64)     | ×    | UNIQUE | セッショントークンのハッシュ |
| expires_at | 有効期限     | DATETIME     | ×    |        | セッションの期限       |
| created_at | 作成日時     | DATETIME     | ×    |        | 初期値：現在日時       |

**制約・インデックス**

- 主キー：`id`
- UNIQUE：`token_hash`
- インデックス：`user_id`
- インデックス：`expires_at`
- 外部キー：`user_id` → `users.id`
- ユーザーが削除された場合、関連セッションも削除する。

**補足**

ログアウト時にセッションを無効化できるよう、セッション情報をデータベースで管理する。トークンそのものではなく、ハッシュ値を保存する。

---

## 5. ビュー定義

### 5.1 vw_student_follow_up（要フォロー学生一覧）

学生の最終活動日時と活動停止日数を集計し、14日以上活動がない学生を判定するビュー。

**参照テーブル**

- users
- student_activity_logs

**表示カラム**

| カラム名             | 論理名     | 内容                |
| ---------------- | ------- | ----------------- |
| student_id       | 学生ID    | users.id          |
| class_id         | クラスID   | 所属クラス             |
| login_id         | ログインID  | 学生のログインID         |
| full_name        | 氏名      | 学生氏名              |
| email            | メールアドレス | 学生のメールアドレス        |
| account_status   | アカウント状態 | active / inactive |
| last_activity_at | 最終活動日時  | 最後に活動した日時         |
| inactive_days    | 未活動日数   | 最終活動からの経過日数       |
| needs_follow_up  | 要フォロー判定 | 1：必要、0：不要         |

**判定方法**

1. `users` から `role = 'student'` のユーザーを抽出する。
2. `student_activity_logs` から本人が操作した履歴（`actor_user_id = student_id`）を取得する。
3. 活動履歴の最新日時を `last_activity_at` とする。
4. 活動履歴がない場合は、ユーザーの作成日時を使用する。
5. 今日の日付と最終活動日を比較する。
6. 未活動日数が14日以上の場合、`needs_follow_up = 1` とする。

**判定式**

```sql
DATEDIFF(
    CURRENT_DATE(),
    DATE(last_activity_at)
) >= 14
```

**注意事項**

- ビューは独立したデータを保存しない。
- 参照元テーブルの更新内容が取得結果に反映される。
- 教員画面では `teacher_classes` と結合し、担当クラスの学生だけを取得する。
- このビュー単体では教員の閲覧権限を制御しない。アクセス制御はアプリケーション側で実施する。

---

## 6. コード値の定義

### 6.1 users.role（ユーザー権限）

| 値             | 意味  | 主な役割            |
| ------------- | --- | --------------- |
| administrator | 管理者 | アカウント管理など       |
| teacher       | 教員  | 担当クラスの学生情報確認・指導 |
| student       | 学生  | 自分の応募・選考情報の管理   |

### 6.2 users.account_status（アカウント状態）

| 値        | 意味 |
| -------- | -- |
| active   | 有効 |
| inactive | 無効 |

### 6.3 applications.status（選考ステータス）

| 値                  | 意味    | 分類  |
| ------------------ | ----- | --- |
| interested         | 応募検討中 | 検討  |
| applied            | 応募済み  | 選考中 |
| document_screening | 書類選考  | 選考中 |
| aptitude_test      | 適性検査  | 選考中 |
| first_interview    | 一次面接  | 選考中 |
| second_interview   | 二次面接  | 選考中 |
| final_interview    | 最終面接  | 選考中 |
| offered            | 内定    | 終了  |
| rejected           | 不合格   | 終了  |
| withdrawn          | 辞退    | 終了  |

### 6.4 selection_events.event_type（イベント種別）

| 値                 | 意味     |
| ----------------- | ------ |
| company_session   | 会社説明会  |
| document_deadline | 書類提出期限 |
| aptitude_test     | 適性検査   |
| interview         | 面接     |
| other             | その他    |

### 6.5 selection_events.status（イベント状態）

| 値         | 意味    |
| --------- | ----- |
| scheduled | 予定    |
| completed | 完了    |
| cancelled | キャンセル |

### 6.6 student_activity_logs.activity_type（活動種別）

| 値                       | 意味       |
| ----------------------- | -------- |
| application_created     | 応募情報登録   |
| application_updated     | 応募情報更新   |
| selection_event_created | 選考イベント登録 |
| selection_event_updated | 選考イベント更新 |
| selection_memo_created  | 選考メモ登録   |
| selection_memo_updated  | 選考メモ更新   |

---

## 7. 保存せず計算で求める項目

以下の項目は独立したカラムとして保存せず、必要なタイミングでSQL集計やアプリケーション側の処理によって算出する。

| 項目        | 算出方法                                     |
| --------- | ---------------------------------------- |
| 応募数       | applications の学生ごとの件数                    |
| 内定数       | applications.status が offered の件数        |
| 活動状況      | 応募・内定・選考状況から判定                           |
| 要フォロー     | vw_student_follow_up.needs_follow_up を参照 |
| 未活動日数     | 今日の日付 − last_activity_at                 |
| 内定率       | 内定数 ÷ 応募数 × 100                          |
| 次回予定までの日数 | selection_events.scheduled_at − 現在日時     |
| クラス別応募数   | クラスに所属する学生の applications 件数を集計           |
| クラス別内定率   | クラスの内定数と応募数から算出                          |

※ 0件の場合の内定率など、計算時の例外処理はアプリケーション側で行う。

---

## 8. 初期データ（開発・デモ用）

### 8.1 初期データの登録方法

初期データは `sql/seeds/` 配下のSQLファイルで登録する。

テーブル作成後、初期データを登録し、最後にビューを作成する。

| 順序 | ファイル                                             | 内容           |
| -: | ------------------------------------------------ | ------------ |
|  1 | sql/tables/01_classes.sql ～ 10_auth_sessions.sql | テーブル作成       |
|  2 | sql/seeds/01_classes.sql                         | クラス初期データ     |
|  3 | sql/seeds/02_users.sql                           | ユーザー初期データ    |
|  4 | sql/seeds/03_teacher_classes.sql                 | 教員担当クラス初期データ |
|  5 | sql/seeds/04_companies.sql                       | 企業初期データ      |
|  6 | sql/seeds/05_applications.sql                    | 応募初期データ      |
|  7 | sql/seeds/06_selection_events.sql                | 選考イベント初期データ  |
|  8 | sql/seeds/07_selection_memos.sql                 | 選考メモ初期データ    |
|  9 | sql/seeds/08_guidance_records.sql                | 指導記録初期データ    |
| 10 | sql/seeds/09_student_activity_logs.sql           | 学生活動履歴初期データ  |
| 11 | sql/views/vw_student_follow_up.sql               | 要フォロー学生ビュー作成 |

### 8.2 初期データ件数

今回のMariaDB実行結果に基づく件数は以下のとおり。

| テーブル                  | 登録件数 |
| --------------------- | ---: |
| classes               |    2 |
| users                 |    8 |
| teacher_classes       |    2 |
| companies             |    5 |
| applications          |    8 |
| selection_events      |    6 |
| selection_memos       |    3 |
| guidance_records      |    4 |
| student_activity_logs |    7 |
| auth_sessions         |    0 |

### 8.3 初期アカウント

| 権限  | ログインID                | 初期パスワード     |
| --- | --------------------- | ----------- |
| 管理者 | admin01               | JsmTest123! |
| 教員  | teacher01             | JsmTest123! |
| 学生  | student01 ～ student06 | JsmTest123! |

※ 開発・デモ用のアカウントであり、本番環境では使用しない。

### 8.4 初期データの注意事項

- 初期データは新規作成した空のデータベースに対して登録する。
- INSERT文は再実行を前提としていない。
- 初期データの一部の日付は、実行日を基準に自動計算される。
- 選考予定には直近7日間のデータが含まれる。
- 要フォロー判定の動作確認用に、14日以上活動がない学生を用意している。
- `auth_sessions` は初期データを登録せず、ログイン時に作成する。

---

## 9. データ管理・整合性に関する仕様

### 9.1 主キー・外部キー

- 各テーブルに主キーを設定する。
- テーブル間の関連は外部キーで管理する。
- 外部キーの削除時動作は、データの役割に応じて CASCADE / SET NULL / RESTRICT を設定する。
- `student_activity_logs.reference_id` は複数テーブルを参照するため、外部キーを設定しない。

### 9.2 一意性制約

| テーブル            | 対象カラム                   | 制約     |
| --------------- | ----------------------- | ------ |
| classes         | school_year, class_name | UNIQUE |
| users           | login_id                | UNIQUE |
| users           | email                   | UNIQUE |
| teacher_classes | teacher_id, class_id    | UNIQUE |
| auth_sessions   | token_hash              | UNIQUE |

### 9.3 権限管理

- 管理者・教員・学生の区別は `users.role` で行う。
- 学生は原則として自分のデータだけを閲覧・編集できる。
- 教員は `teacher_classes` に登録された担当クラスの学生情報を閲覧できる。
- 教員の担当範囲はサーバー側で確認する。
- URLや画面表示だけで権限を制御せず、API側でも認可処理を行う。

### 9.4 パスワード・セッション管理

- パスワードはハッシュ化して保存する。
- 初期データのパスワードハッシュは Argon2id 形式。
- ログイン状態は `auth_sessions` で管理する。
- セッショントークンはハッシュ化して保存する。
- 有効期限を超えたセッションは認証に使用しない。
- ログアウト時には対象セッションを無効化する。

---

## 10. SQLファイル構成

```text
sql/
├── tables/
│   ├── 01_classes.sql
│   ├── 02_users.sql
│   ├── 03_teacher_classes.sql
│   ├── 04_companies.sql
│   ├── 05_applications.sql
│   ├── 06_selection_events.sql
│   ├── 07_selection_memos.sql
│   ├── 08_guidance_records.sql
│   ├── 09_student_activity_logs.sql
│   └── 10_auth_sessions.sql
│
├── seeds/
│   ├── 01_classes.sql
│   ├── 02_users.sql
│   ├── 03_teacher_classes.sql
│   ├── 04_companies.sql
│   ├── 05_applications.sql
│   ├── 06_selection_events.sql
│   ├── 07_selection_memos.sql
│   ├── 08_guidance_records.sql
│   └── 09_student_activity_logs.sql
│
└── views/
    └── vw_student_follow_up.sql
```

### 10.1 テーブル作成

```bash
cat sql/tables/*.sql | mariadb -u jsmsystem_user -p jsmsystem
```

### 10.2 初期データ登録

```bash
cat sql/seeds/*.sql | mariadb -u jsmsystem_user -p jsmsystem
```

### 10.3 ビュー作成

```bash
mariadb -u jsmsystem_user -p jsmsystem < sql/views/vw_student_follow_up.sql
```

※ 上記は新規作成した空のデータベースに対して、各SQLを一度だけ実行する手順である。

---

## 11. 今後の検討事項

### 11.1 データベース制約だけでは保証されない整合性

以下は現在のSQL定義では完全には保証されず、アプリケーション側で検証する必要がある。

| 項目           | 現状                                         | 検討事項                     |
| ------------ | ------------------------------------------ | ------------------------ |
| ユーザー権限と担当クラス | teacher_classes.teacher_id は users.id を参照  | 登録対象が教員であることをサーバー側で確認    |
| 応募者の権限       | applications.student_id は users.id を参照     | 対象ユーザーが学生であることを確認        |
| 指導者の権限       | guidance_records.teacher_id は users.id を参照 | 対象ユーザーが教員であることを確認        |
| 選考メモの整合性     | application_id と student_id を別々に保持         | メモの学生と応募情報の学生が一致することを確認  |
| 活動履歴の参照先     | reference_id に外部キーなし                       | activity_type に応じて参照先を検証 |
| クラス所属        | users.class_id はNULL可                      | 学生に必要なクラスが設定されているか確認     |

### 11.2 機能拡張

- 教員の担当クラス変更履歴の管理
- 活動履歴の対象レコード参照の厳密化
- 学生の活動状況の分析
- 指導記録に対する対応完了状態の管理
- セッションの期限切れデータの定期削除
- 応募・選考状況の集計機能の拡張
