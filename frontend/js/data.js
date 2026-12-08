// =========================================================================
// 定数・デモアカウント・マスターデータ定義
// =========================================================================
const CURRENT_DATE = new Date("2026-11-26T00:00:00");
const FOLLOWUP_THRESHOLD_DAYS = 14;

const AUTH_ACCOUNTS = [
    { login_id: "24001", password: "password123", role: "student", student_id: 1, display_name: "24001 / 山田 太郎" },
    { login_id: "24002", password: "password123", role: "student", student_id: 2, display_name: "24002 / 佐藤 花子" },
    { login_id: "t-sato@school.ac.jp", password: "teacher123", role: "teacher", display_name: "佐藤 先生" },
    { login_id: "teacher01", password: "teacher123", role: "teacher", display_name: "佐藤 先生" }
];

const STATUS_BADGE_MAP = {
    "検討中": "bg-secondary",
    "書類選考": "bg-info text-dark",
    "一次面接": "bg-primary",
    "二次面接": "bg-primary",
    "最終面接": "bg-warning text-dark",
    "内定": "bg-success",
    "お見送り": "bg-danger"
};

const STAGES = ["検討中", "書類選考", "一次面接", "二次面接", "最終面接", "内定"];

const classMaster = [
    { class_id: "CT3A", department: "情報総合学科", class_name: "3年A組", teacher_name: "担任：佐藤 先生" },
    { class_id: "CT3B", department: "情報総合学科", class_name: "3年B組", teacher_name: "担任：高橋 先生" },
    { class_id: "NW2A", department: "ネットワークセキュリティ科", class_name: "2年A組", teacher_name: "担任：田中 先生" }
];

let allStudents = [
    {
        student_id: 1, class_id: "CT3A", student_number: "24001", name: "山田 太郎", desired_job: "Webエンジニア",
        activity_status: "内定獲得", applied_count: 3, offer_count: 1, updated_at: "2026-11-22",
        applications: [
            {
                id: 1,
                company_name: "株式会社テックネクスト",
                job_title: "Webエンジニア",
                status: "一次面接",
                next_event_date: "2026-11-26",
                memo: "技術質問でLaravelのMVC構成について聞かれた。結論ファーストで答える意識が必要。",
                teacher_memo: "逆質問で開発チームのコードレビュー体制を聞くようアドバイス。"
            },
            {
                id: 2,
                company_name: "クラウドシステムズ株式会社",
                job_title: "インフラエンジニア",
                status: "書類選考",
                next_event_date: "2026-11-28",
                memo: "履歴書とポートフォリオ提出準備中。",
                teacher_memo: "自己PRの結論を1行目に持ってくるよう添削。"
            },
            {
                id: 3,
                company_name: "名古屋ITソリューションズ",
                job_title: "SIer/SE",
                status: "内定",
                next_event_date: "",
                memo: "最終面接でチーム開発でのリーダー経験を評価された！",
                teacher_memo: "他社選考状況を共有し、回答期限の調整を指導。"
            }
        ],
        general_notes: [
            { created_at: "2026-11-18 15:30", note_text: "第一志望群の面接対策を実施。受け答えは安定している。" }
        ]
    },
    {
        student_id: 2, class_id: "CT3A", student_number: "24002", name: "佐藤 花子", desired_job: "SIer/SE",
        activity_status: "活動中", applied_count: 5, offer_count: 0, updated_at: "2026-11-21",
        applications: [
            { id: 201, company_name: "中部デジタルシステムズ", job_title: "SIer/SE", status: "書類選考", next_event_date: "2026-11-29", memo: "適性検査SPIを受験完了。", teacher_memo: "志望動機に地元企業を選んだ理由を補強。" },
            { id: 202, company_name: "東海情報サービス", job_title: "SIer/SE", status: "二次面接", next_event_date: "2026-11-28", memo: "一次面接は通過。次は部長面接。", teacher_memo: "キャリアプラン（3年後の目標）を言語化させた。" }
        ],
        general_notes: [{ created_at: "2026-11-12 16:00", note_text: "書類通過率は高いので面接練習を重点的に実施。" }]
    },
    {
        student_id: 3, class_id: "CT3A", student_number: "24003", name: "鈴木 健太", desired_job: "インフラエンジニア",
        activity_status: "未応募/停滞", applied_count: 0, offer_count: 0, updated_at: "2026-11-05",
        applications: [
            { id: 301, company_name: "株式会社ネットガード", job_title: "インフラエンジニア", status: "検討中", next_event_date: "", memo: "会社説明会に参加予定。", teacher_memo: "まずは説明会エントリーを今週中に完了させる。" }
        ],
        general_notes: [{ created_at: "2026-11-05 14:10", note_text: "履歴書作成で手が止まっている様子。来週個別面談を設定。" }]
    },
    {
        student_id: 4, class_id: "CT3A", student_number: "24004", name: "高橋 美咲", desired_job: "Webエンジニア",
        activity_status: "内定獲得", applied_count: 4, offer_count: 2, updated_at: "2026-11-24",
        applications: [
            { id: 401, company_name: "株式会社クリエイトウェブ", job_title: "Webエンジニア", status: "内定", next_event_date: "", memo: "フロントエンド開発職で内定。", teacher_memo: "条件面談の結果を確認。" },
            { id: 402, company_name: "株式会社ネクストステージ", job_title: "Webエンジニア", status: "書類選考", next_event_date: "2026-11-30", memo: "追加で挑戦中。", teacher_memo: "作品URLの動作確認済み。" }
        ],
        general_notes: []
    },
    {
        student_id: 5, class_id: "CT3A", student_number: "24005", name: "伊藤 翔太", desired_job: "IT営業",
        activity_status: "活動中", applied_count: 2, offer_count: 0, updated_at: "2026-11-08",
        applications: [
            { id: 501, company_name: "株式会社ビジネスソリューション", job_title: "IT営業", status: "書類選考", next_event_date: "", memo: "書類結果待ち。", teacher_memo: "結果待ちの間に並行して2社エントリーするよう指導。" }
        ],
        general_notes: [{ created_at: "2026-11-08 11:20", note_text: "書類提出後から更新が止まっているため声かけが必要。" }]
    },
    {
        student_id: 6, class_id: "CT3B", student_number: "24101", name: "渡辺 陸", desired_job: "Webエンジニア",
        activity_status: "活動中", applied_count: 3, offer_count: 0, updated_at: "2026-11-23",
        applications: [
            { id: 601, company_name: "株式会社アルファテック", job_title: "Webエンジニア", status: "書類選考", next_event_date: "2026-11-29", memo: "GitHubのREADMEを整備して提出。", teacher_memo: "開発背景の記載を評価。" }
        ],
        general_notes: []
    },
    {
        student_id: 7, class_id: "CT3B", student_number: "24102", name: "小林 結衣", desired_job: "SIer/SE",
        activity_status: "内定獲得", applied_count: 4, offer_count: 1, updated_at: "2026-11-25",
        applications: [
            { id: 701, company_name: "名城システム開発", job_title: "SIer/SE", status: "内定", next_event_date: "", memo: "第一志望から内定獲得！", teacher_memo: "内定承諾書提出済み。" }
        ],
        general_notes: []
    },
    {
        student_id: 8, class_id: "CT3B", student_number: "24103", name: "加藤 大輝", desired_job: "インフラエンジニア",
        activity_status: "活動中", applied_count: 1, offer_count: 0, updated_at: "2026-11-01",
        applications: [
            { id: 801, company_name: "株式会社クラウドベース", job_title: "インフラエンジニア", status: "書類選考", next_event_date: "", memo: "ES提出済み。", teacher_memo: "面接日程の連絡が来ていないか確認。" }
        ],
        general_notes: []
    },
    {
        student_id: 9, class_id: "NW2A", student_number: "25001", name: "吉田 陽向", desired_job: "インフラエンジニア",
        activity_status: "活動中", applied_count: 2, offer_count: 0, updated_at: "2026-11-22",
        applications: [
            { id: 901, company_name: "セキュアネットワークス株式会社", job_title: "セキュリティエンジニア", status: "一次面接", next_event_date: "2026-11-28", memo: "ネットワーク基礎知識を復習中。", teacher_memo: "CCNA学習内容をアピールするよう指導。" }
        ],
        general_notes: []
    },
    {
        student_id: 10, class_id: "NW2A", student_number: "25002", name: "松本 凛", desired_job: "インフラエンジニア",
        activity_status: "未応募/停滞", applied_count: 0, offer_count: 0, updated_at: "2026-11-02",
        applications: [],
        general_notes: []
    }
];
