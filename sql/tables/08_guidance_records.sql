-- guidance_records: 教員から学生への指導記録
CREATE TABLE IF NOT EXISTS guidance_records (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    student_id INT UNSIGNED NOT NULL,
    teacher_id INT UNSIGNED NOT NULL,
    guidance_content TEXT NOT NULL,
    follow_up_required TINYINT(1) NOT NULL DEFAULT 0,
    follow_up_due_at DATETIME NULL,
    guidance_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_guidance_student_date (student_id, guidance_date),
    KEY idx_guidance_teacher (teacher_id),
    KEY idx_guidance_follow_up (follow_up_required, follow_up_due_at),
    CONSTRAINT fk_guidance_student
        FOREIGN KEY (student_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_guidance_teacher
        FOREIGN KEY (teacher_id) REFERENCES users(id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
