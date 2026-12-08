-- selection_events: 説明会・締切・試験・面接などの日程
CREATE TABLE IF NOT EXISTS selection_events (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    application_id INT UNSIGNED NOT NULL,
    event_type ENUM(
        'company_session',
        'document_deadline',
        'aptitude_test',
        'interview',
        'other'
    ) NOT NULL DEFAULT 'other',
    title VARCHAR(200) NOT NULL,
    scheduled_at DATETIME NOT NULL,
    end_at DATETIME NULL,
    location VARCHAR(255) NULL,
    event_notes TEXT NULL,
    reminder_minutes_before INT UNSIGNED NOT NULL DEFAULT 60,
    status ENUM('scheduled', 'completed', 'cancelled') NOT NULL DEFAULT 'scheduled',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_selection_events_schedule (scheduled_at, status),
    KEY idx_selection_events_application (application_id),
    CONSTRAINT fk_selection_events_application
        FOREIGN KEY (application_id) REFERENCES applications(id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
