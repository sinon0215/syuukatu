-- 開発用初期データ: 学生自身が行った就活データ更新履歴
-- 14日以上未更新の学生と、最近更新した学生の両方を用意する。
INSERT INTO student_activity_logs
    (id, student_id, actor_user_id, activity_type, reference_id, activity_detail, created_at)
VALUES
(1, 2, 2, 'application_created', 1, '企業への応募を登録', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 2 DAY)),
(2, 2, 2, 'selection_event_created', 1, '一次面接の日程を登録', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 2 DAY) + INTERVAL 10 MINUTE),
(3, 3, 3, 'selection_memo_created', 2, '選考メモを登録', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 1 DAY)),
(4, 4, 4, 'application_created', 5, '企業への関心を登録', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 20 DAY)),
(5, 5, 5, 'application_created', 6, '応募情報を登録', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 30 DAY)),
(6, 6, 6, 'selection_memo_updated', 3, '選考メモを更新', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 3 DAY)),
(7, 7, 7, 'application_updated', 8, '選考状況を更新', DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 35 DAY));
