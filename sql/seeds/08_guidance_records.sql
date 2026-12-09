-- 開発用初期データ: 教員の指導記録
INSERT INTO guidance_records
    (id, student_id, teacher_id, guidance_content, follow_up_required, follow_up_due_at, guidance_date)
VALUES
(1, 2, 1, '一次面接に向けて、志望動機と自己PRを具体化するよう指導。', 1, TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 3 DAY), '17:00:00'), TIMESTAMP(DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 2 DAY), '15:00:00')),
(2, 3, 1, '内定後の提出書類と回答期限を確認。', 0, NULL, TIMESTAMP(DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 5 DAY), '13:00:00')),
(3, 4, 1, '企業研究の進め方と応募書類の見直しを指導。', 1, TIMESTAMP(DATE_ADD(CURRENT_DATE(), INTERVAL 5 DAY), '17:00:00'), TIMESTAMP(DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 3 DAY), '10:00:00')),
(4, 6, 1, '二次面接後に振り返りを記録するよう案内。', 0, NULL, TIMESTAMP(DATE_SUB(CURRENT_TIMESTAMP(), INTERVAL 4 DAY), '11:00:00'));
