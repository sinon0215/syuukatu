-- 仮データ: 教員の担当クラス
INSERT INTO teacher_classes (id, teacher_id, class_id) VALUES
(1, 1, 1),
(2, 1, 2)
ON DUPLICATE KEY UPDATE
    teacher_id = VALUES(teacher_id),
    class_id = VALUES(class_id);
