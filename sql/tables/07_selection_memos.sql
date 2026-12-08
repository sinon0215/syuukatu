-- selection_memos: 選考ごとの記録・振り返り
CREATE TABLE IF NOT EXISTS selection_memos (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    application_id INT UNSIGNED NOT NULL,
    event_id INT UNSIGNED NULL,
    student_id INT UNSIGNED NOT NULL,
    memo_content TEXT NULL,
    reflection TEXT NULL,
    next_action TEXT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_selection_memos_student (student_id, created_at),
    KEY idx_selection_memos_application (application_id),
    KEY idx_selection_memos_event (event_id),
    CONSTRAINT fk_selection_memos_application
        FOREIGN KEY (application_id) REFERENCES applications(id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_selection_memos_event
        FOREIGN KEY (event_id) REFERENCES selection_events(id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_selection_memos_student
        FOREIGN KEY (student_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
