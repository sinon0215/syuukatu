-- 既存DB用migration: 管理者アカウント管理に必要なusers拡張
-- 対象: MariaDB 10.11
-- 注意: このmigrationは既存DBに一度だけ適用する。新規DBでは sql/tables/02_users.sql を使用する。

ALTER TABLE users
    MODIFY COLUMN role ENUM('administrator', 'student', 'teacher') NOT NULL,
    ADD COLUMN must_change_password TINYINT(1) NOT NULL DEFAULT 0
        AFTER account_status,
    ADD COLUMN created_by_user_id INT UNSIGNED NULL
        AFTER must_change_password,
    ADD KEY idx_users_created_by (created_by_user_id),
    ADD CONSTRAINT fk_users_created_by
        FOREIGN KEY (created_by_user_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE SET NULL;
