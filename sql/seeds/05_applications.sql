-- 仮データ: 応募・選考状況
INSERT INTO applications
    (id, student_id, company_id, position_name, status, applied_at, notes)
VALUES
(1, 2, 1, 'システムエンジニア', 'first_interview', '2026-11-10', '一次面接に向けて準備中'),
(2, 2, 2, 'プログラマー', 'applied', '2026-11-25', '書類選考待ち'),
(3, 3, 3, 'ネットワークエンジニア', 'offered', '2026-10-20', '内定'),
(4, 3, 4, 'Webエンジニア', 'document_screening', '2026-11-28', '書類選考中'),
(5, 4, 5, '技術職', 'interested', NULL, '企業研究中'),
(6, 5, 1, 'システムエンジニア', 'aptitude_test', '2026-11-18', '適性検査の案内あり'),
(7, 6, 2, 'プログラマー', 'second_interview', '2026-11-05', '二次面接予定'),
(8, 7, 3, 'ネットワークエンジニア', 'rejected', '2026-10-15', '選考終了')
ON DUPLICATE KEY UPDATE
    student_id = VALUES(student_id),
    company_id = VALUES(company_id),
    position_name = VALUES(position_name),
    status = VALUES(status),
    applied_at = VALUES(applied_at),
    notes = VALUES(notes);
