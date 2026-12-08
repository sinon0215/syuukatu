-- 仮データ: 企業
INSERT INTO companies
    (id, company_name, industry, location, website, description, created_by)
VALUES
(1, '株式会社サンプルテック', '情報通信', '愛知県名古屋市', 'https://example.test/sample-tech', 'システム開発を行う仮の企業です。', 1),
(2, '東海ソフトウェア株式会社', 'ソフトウェア', '愛知県豊田市', 'https://example.test/tokai-soft', '業務システム開発を行う仮の企業です。', 1),
(3, '中部ネットワーク株式会社', '情報通信', '愛知県名古屋市', 'https://example.test/chubu-net', 'ネットワーク運用を行う仮の企業です。', 1),
(4, '未来デザイン株式会社', 'サービス', '愛知県岡崎市', 'https://example.test/mirai-design', 'Webサービスを運営する仮の企業です。', 1),
(5, '三河エンジニアリング株式会社', '製造・技術', '愛知県豊橋市', 'https://example.test/mikawa-eng', '技術支援を行う仮の企業です。', 1)
ON DUPLICATE KEY UPDATE
    company_name = VALUES(company_name),
    industry = VALUES(industry),
    location = VALUES(location),
    website = VALUES(website),
    description = VALUES(description),
    created_by = VALUES(created_by);
