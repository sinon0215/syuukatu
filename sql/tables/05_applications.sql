-- applications: 学生ごとの応募・選考管理
CREATE TABLE IF NOT EXISTS applications (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    student_id INT UNSIGNED NOT NULL,
    company_id INT UNSIGNED NOT NULL,
    position_name VARCHAR(150) NULL,
    status ENUM(
        'interested',
        'applied',
        'document_screening',
        'aptitude_test',
        'first_interview',
        'second_interview',
        'final_interview',
        'offered',
        'rejected',
        'withdrawn'
    ) NOT NULL DEFAULT 'interested',
    applied_at DATE NULL,
    notes TEXT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_applications_student_status (student_id, status),
    KEY idx_applications_company (company_id),
    CONSTRAINT fk_applications_student
        FOREIGN KEY (student_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_applications_company
        FOREIGN KEY (company_id) REFERENCES companies(id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
