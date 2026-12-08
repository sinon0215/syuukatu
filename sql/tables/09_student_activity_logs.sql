-- student_activity_logs: 学生側の就活データ更新履歴
-- reference_id は対象テーブルをまたぐため、外部キーではなくアプリケーション側で整合性を確認する。
CREATE TABLE IF NOT EXISTS student_activity_logs (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    student_id INT UNSIGNED NOT NULL,
    actor_user_id INT UNSIGNED NOT NULL,
    activity_type ENUM(
        'application_created',
        'application_updated',
        'selection_event_created',
        'selection_event_updated',
        'selection_memo_created',
        'selection_memo_updated'
    ) NOT NULL,
    reference_id INT UNSIGNED NULL,
    activity_detail VARCHAR(500) NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_activity_student_created (student_id, created_at),
    KEY idx_activity_actor (actor_user_id),
    KEY idx_activity_type (activity_type),
    CONSTRAINT fk_activity_student
        FOREIGN KEY (student_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_activity_actor
        FOREIGN KEY (actor_user_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
