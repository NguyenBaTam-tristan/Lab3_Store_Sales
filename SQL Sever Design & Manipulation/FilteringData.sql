-- =======================================================
-- PHẦN 1: XỬ LÝ GIÁ TRỊ NULL CỦA GIÁ DẦU
-- =======================================================
WITH CTE_Oil AS (
    SELECT date, dcoilwtico,
           LAST_VALUE(dcoilwtico) IGNORE NULLS OVER (ORDER BY date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS ImputedOil
    FROM oil
)
UPDATE o
SET o.dcoilwtico = c.ImputedOil
FROM oil o
JOIN CTE_Oil c ON o.date = c.date
WHERE o.dcoilwtico IS NULL;
GO -- <--- Thêm GO ở đây

-- =======================================================
-- PHẦN 2: KIỂM TRA ĐỊNH DẠNG NGÀY THÁNG
-- =======================================================
SELECT TOP 10 date FROM holidays_events;
GO -- <--- Thêm GO ở đây

-- =======================================================
-- PHẦN 3: TẠO MASTER VIEW TỔNG HỢP
-- =======================================================
CREATE VIEW View_Master_Train_Data AS
SELECT 
    t.id, t.date, t.store_nbr, s.city, s.state,
    s.type AS store_type, s.cluster, t.family AS product_family,
    t.sales, t.onpromotion, o.dcoilwtico AS oil_price,
    tr.transactions, h.type AS holiday_type, h.description AS holiday_description
FROM train t
LEFT JOIN stores s ON t.store_nbr = s.store_nbr
LEFT JOIN oil o ON t.date = o.date
LEFT JOIN transactions tr ON t.date = tr.date AND t.store_nbr = tr.store_nbr
LEFT JOIN holidays_events h ON t.date = h.date;
GO -- <--- Thêm GO ở đây

SELECT TOP 100 * FROM View_Master_Train_Data;


SELECT COUNT(*) AS total_stores FROM stores;
SELECT COUNT(*) AS total_oil FROM oil;
SELECT COUNT(*) AS total_train FROM train;


INSERT INTO stores SELECT * FROM stores_temp;
INSERT INTO train SELECT * FROM train_temp;
INSERT INTO oil SELECT * FROM oil_temp;
INSERT INTO transactions SELECT * FROM transactions_temp;
INSERT INTO test SELECT * FROM test_temp;
INSERT INTO holidays_events SELECT * FROM holidays_events_temp;


SELECT TOP 100 * FROM oil ORDER BY date ASC;