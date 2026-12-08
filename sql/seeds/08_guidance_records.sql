-- 仮データ: 教員の指導記録
INSERT INTO guidance_records
    (id, student_id, teacher_id, guidance_content, follow_up_required, follow_up_due_at, guidance_date)
VALUES
(1, 2, 1, '一次面接に向けて、志望動機と自己PRを具体化するよう指導。', 1, '2026-12-03 17:00:00', '2026-11-28 15:00:00'),
(2, 3, 1, '内定後の提出書類と回答期限を確認。', 0, NULL, '2026-11-25 13:00:00'),
(3, 4, 1, '企業研究の進め方と応募書類の見直しを指導。', 1, '2026-12-05 17:00:00', '2026-11-27 10:00:00'),
(4, 6, 1, '二次面接後に振り返りを記録するよう案内。', 0, NULL, '2026-11-26 11:00:00')
ON DUPLICATE KEY UPDATE
    student_id = VALUES(student_id),
    teacher_id = VALUES(teacher_id),
    guidance_content = VALUES(guidance_content),
    follow_up_required = VALUES(follow_up_required),
    follow_up_due_at = VALUES(follow_up_due_at),
    guidance_date = VALUES(guidance_date);
