-- 仮データ: クラス
INSERT INTO classes (id, class_name, school_year) VALUES
(1, '情報システム科 A組', 2027),
(2, '情報システム科 B組', 2027)
ON DUPLICATE KEY UPDATE
    class_name = VALUES(class_name),
    school_year = VALUES(school_year);
