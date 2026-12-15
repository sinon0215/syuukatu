-- 開発用初期データ: 直近7日間の予定を含む選考日程
INSERT INTO selection_events
    (id, application_id, event_type, title, scheduled_at, end_at, location, event_notes, reminder_minutes_before, status)
VALUES
(1, 1, 'interview', 'サンプルテック 一次面接', TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 1 DAY), '10:00:00'), TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 1 DAY), '11:00:00'), 'オンライン', '事前に企業研究を確認', 60, 'scheduled'),
(2, 2, 'document_deadline', '東海ソフトウェア 書類提出期限', TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 2 DAY), '17:00:00'), NULL, 'Web提出', '履歴書・成績証明書', 1440, 'scheduled'),
(3, 4, 'company_session', '未来デザイン 会社説明会', TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 3 DAY), '13:00:00'), TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 3 DAY), '14:30:00'), 'オンライン', NULL, 60, 'scheduled'),
(4, 6, 'aptitude_test', 'サンプルテック 適性検査', TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 4 DAY), '09:30:00'), TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 4 DAY), '11:00:00'), '自宅', '受検環境を事前確認', 120, 'scheduled'),
(5, 7, 'interview', '東海ソフトウェア 二次面接', TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 6 DAY), '14:00:00'), TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 6 DAY), '15:00:00'), '本社', NULL, 60, 'scheduled'),
(6, 3, 'interview', '中部ネットワーク 最終面接（完了）', TIMESTAMP(DATE_SUB(CURRENT_DATE(), INTERVAL 20 DAY), '10:00:00'), TIMESTAMP(DATE_SUB(CURRENT_DATE(), INTERVAL 20 DAY), '11:00:00'), '本社', NULL, 60, 'completed');
