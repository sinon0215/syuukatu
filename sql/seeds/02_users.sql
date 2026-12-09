-- 仮データ: アカウント
-- ローカル開発専用の初期管理者アカウント。
-- login_id: admin01 / 初期パスワード: JsmTest123!
-- 初回ログイン時に必ず変更する。本番環境でこの固定アカウントを使用しない。
INSERT INTO users
    (id, class_id, login_id, email, password_hash, full_name, role, account_status, must_change_password, created_by_user_id, created_at)
VALUES
    (100, NULL, 'admin01', 'admin01@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', 'システム管理者', 'administrator', 'active', 1, NULL, '2026-04-01 09:00:00')
ON DUPLICATE KEY UPDATE
    email = VALUES(email), password_hash = VALUES(password_hash),
    full_name = VALUES(full_name), role = VALUES(role),
    account_status = VALUES(account_status),
    must_change_password = VALUES(must_change_password),
    created_by_user_id = VALUES(created_by_user_id);

-- ローカル開発専用の共通テストパスワード: JsmTest123!
-- password_hash は Argon2id。ログイン実装も Argon2id 検証に対応させること。
INSERT INTO users
    (id, class_id, login_id, email, password_hash, full_name, role, account_status, must_change_password, created_by_user_id, created_at)
VALUES
    (1, NULL, 'teacher01', 'teacher01@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '山田 太郎', 'teacher', 'active', 0, 100, '2026-04-01 09:00:00'),
    (2, 1, 'student01', 'student01@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '佐藤 花子', 'student', 'active', 0, 100, '2026-04-01 09:00:00'),
    (3, 1, 'student02', 'student02@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '鈴木 一郎', 'student', 'active', 0, 100, '2026-04-01 09:00:00'),
    (4, 1, 'student03', 'student03@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '高橋 美咲', 'student', 'active', 0, 100, '2026-04-01 09:00:00'),
    (5, 2, 'student04', 'student04@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '田中 健太', 'student', 'active', 0, 100, '2026-04-01 09:00:00'),
    (6, 2, 'student05', 'student05@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '伊藤 葵', 'student', 'active', 0, 100, '2026-04-01 09:00:00'),
    (7, 2, 'student06', 'student06@example.test', '$argon2id$v=19$m=65536,t=3,p=4$+Rk1f1xdsEaGtt4qa9qrWw$PX0LvRxyWs4EXHvS0j1No0BE0zgjFRZiHaARbYFiJt4', '渡辺 陸', 'student', 'active', 0, 100, '2026-04-01 09:00:00')
ON DUPLICATE KEY UPDATE
    class_id = VALUES(class_id),
    email = VALUES(email),
    password_hash = VALUES(password_hash),
    full_name = VALUES(full_name),
    role = VALUES(role),
    account_status = VALUES(account_status),
    must_change_password = VALUES(must_change_password),
    created_by_user_id = VALUES(created_by_user_id);
