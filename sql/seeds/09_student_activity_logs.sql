-- 仮データ: 学生自身が行った就活データ更新履歴
-- 14日以上未更新の学生と、最近更新した学生の両方を用意する。
INSERT INTO student_activity_logs
    (id, student_id, actor_user_id, activity_type, reference_id, activity_detail, created_at)
VALUES
(1, 2, 2, 'application_created', 1, '企業への応募を登録', '2026-11-29 10:00:00'),
(2, 2, 2, 'selection_event_created', 1, '一次面接の日程を登録', '2026-11-29 10:10:00'),
(3, 3, 3, 'selection_memo_created', 2, '選考メモを登録', '2026-11-30 14:00:00'),
(4, 4, 4, 'application_created', 5, '企業への関心を登録', '2026-11-12 09:00:00'),
(5, 5, 5, 'application_created', 6, '応募情報を登録', '2026-11-10 11:00:00'),
(6, 6, 6, 'selection_memo_updated', 3, '選考メモを更新', '2026-11-28 16:00:00'),
(7, 7, 7, 'application_updated', 8, '選考状況を更新', '2026-11-05 13:00:00')
ON DUPLICATE KEY UPDATE
    student_id = VALUES(student_id),
    actor_user_id = VALUES(actor_user_id),
    activity_type = VALUES(activity_type),
    reference_id = VALUES(reference_id),
    activity_detail = VALUES(activity_detail),
    created_at = VALUES(created_at);
