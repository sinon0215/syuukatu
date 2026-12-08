-- 仮データ: 直近7日間の予定を含む選考日程
INSERT INTO selection_events
    (id, application_id, event_type, title, scheduled_at, end_at, location, event_notes, reminder_minutes_before, status)
VALUES
(1, 1, 'interview', 'サンプルテック 一次面接', '2026-12-02 10:00:00', '2026-12-02 11:00:00', 'オンライン', '事前に企業研究を確認', 60, 'scheduled'),
(2, 2, 'document_deadline', '東海ソフトウェア 書類提出期限', '2026-12-03 17:00:00', NULL, 'Web提出', '履歴書・成績証明書', 1440, 'scheduled'),
(3, 4, 'company_session', '未来デザイン 会社説明会', '2026-12-04 13:00:00', '2026-12-04 14:30:00', 'オンライン', NULL, 60, 'scheduled'),
(4, 6, 'aptitude_test', 'サンプルテック 適性検査', '2026-12-05 09:30:00', '2026-12-05 11:00:00', '自宅', '受検環境を事前確認', 120, 'scheduled'),
(5, 7, 'interview', '東海ソフトウェア 二次面接', '2026-12-08 14:00:00', '2026-12-08 15:00:00', '本社', NULL, 60, 'scheduled'),
(6, 3, 'interview', '中部ネットワーク 最終面接（完了）', '2026-11-20 10:00:00', '2026-11-20 11:00:00', '本社', NULL, 60, 'completed')
ON DUPLICATE KEY UPDATE
    application_id = VALUES(application_id),
    event_type = VALUES(event_type),
    title = VALUES(title),
    scheduled_at = VALUES(scheduled_at),
    end_at = VALUES(end_at),
    location = VALUES(location),
    event_notes = VALUES(event_notes),
    reminder_minutes_before = VALUES(reminder_minutes_before),
    status = VALUES(status);
