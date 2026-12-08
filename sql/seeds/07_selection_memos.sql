-- 仮データ: 選考メモ・振り返り
INSERT INTO selection_memos
    (id, application_id, event_id, student_id, memo_content, reflection, next_action)
VALUES
(1, 1, 1, 2, '面接で聞かれそうな質問を整理した。', '自己PRを具体例とともに説明する必要がある。', '模擬面接を行う。'),
(2, 3, 6, 3, '最終面接を実施。', '志望理由を落ち着いて説明できた。', '内定条件を確認する。'),
(3, 7, 5, 6, '二次面接の質問内容を記録する欄。', '面接後に振り返りを入力する。', '面接後にメモを更新する。')
ON DUPLICATE KEY UPDATE
    application_id = VALUES(application_id),
    event_id = VALUES(event_id),
    student_id = VALUES(student_id),
    memo_content = VALUES(memo_content),
    reflection = VALUES(reflection),
    next_action = VALUES(next_action);
