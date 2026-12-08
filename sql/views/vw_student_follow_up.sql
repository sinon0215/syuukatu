-- 学生の最終就活データ更新日と、14日以上未更新かどうかを集計するビュー
-- 教員画面では teacher_classes と結合し、担当クラスの学生だけを取得すること。
CREATE OR REPLACE VIEW vw_student_follow_up AS
SELECT
    u.id AS student_id,
    u.class_id,
    u.login_id,
    u.full_name,
    u.email,
    u.account_status,
    COALESCE(MAX(sal.created_at), u.created_at) AS last_activity_at,
    DATEDIFF(CURRENT_DATE(), DATE(COALESCE(MAX(sal.created_at), u.created_at))) AS inactive_days,
    CASE
        WHEN DATEDIFF(CURRENT_DATE(), DATE(COALESCE(MAX(sal.created_at), u.created_at))) >= 14
        THEN 1 ELSE 0
    END AS needs_follow_up
FROM users AS u
LEFT JOIN student_activity_logs AS sal
    ON sal.student_id = u.id
   AND sal.actor_user_id = u.id
WHERE u.role = 'student'
GROUP BY
    u.id, u.class_id, u.login_id, u.full_name, u.email,
    u.account_status, u.created_at;
