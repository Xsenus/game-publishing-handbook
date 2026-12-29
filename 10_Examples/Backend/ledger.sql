-- PostgreSQL. Учебная схема одной выдачи на проверенную транзакцию.
-- Запрос выполняет доверенный обработчик, который уже сверил магазин, SKU и владельца.
CREATE TABLE confirmed_order (
    channel text NOT NULL, environment text NOT NULL, app_id text NOT NULL,
    tx_id text NOT NULL, player_id uuid NOT NULL, sku text NOT NULL,
    units integer NOT NULL CHECK (units > 0), recorded_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY(channel,environment,app_id,tx_id)
);
CREATE TABLE inventory (
    player_id uuid NOT NULL, sku text NOT NULL, amount bigint NOT NULL CHECK (amount >= 0),
    PRIMARY KEY(player_id,sku)
);
PREPARE deliver(text,text,text,text,uuid,text,integer) AS
WITH accepted AS (
    INSERT INTO confirmed_order(channel,environment,app_id,tx_id,player_id,sku,units)
    VALUES($1,$2,$3,$4,$5,$6,$7) ON CONFLICT DO NOTHING
    RETURNING player_id,sku,units
)
INSERT INTO inventory AS inv(player_id,sku,amount)
SELECT player_id,sku,units FROM accepted
ON CONFLICT(player_id,sku) DO UPDATE SET amount=inv.amount+EXCLUDED.amount
RETURNING amount;
-- Пустой результат означает повтор. Сверить исходную запись и владельца.
-- Событие завершения операции для провайдера включить в ту же транзакцию через outbox.
