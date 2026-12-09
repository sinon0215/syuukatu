-- classes: 学年・クラス
CREATE TABLE classes (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    class_name VARCHAR(100) NOT NULL,
    school_year SMALLINT UNSIGNED NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_classes_school_year_name (school_year, class_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
