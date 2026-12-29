# RuStore · Обновление без потери данных

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный APK либо AAB до 5 ГБ, для AAB каждый сформированный APK тоже до 5 ГБ. Подпись совместима с обновлением. Не предполагать наличие GMS.

Ориентир до 6 дней. Отвечать в Консоли, приложить проверяемый вход и сценарий. Проверить установку поверх рабочей версии.

Начните с предыдущей публичной версии. Получите сохранение, измените язык, подготовьте тестовое право. Обновите без удаления, сравните инвентарь и снимок прогресса.

## Проверки площадки

- [ ] **RU-022 · Паритет релизов** — P1 / A / Всегда / Обновление
  - Сверить версию и возможности с другими магазинами.
  - Проверка — Сравнить даты, номера и содержание обновлений. Ожидается — Нет отставания без разбора с площадкой.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §8.5.

## Общие проверки этой сборки

- [ ] **ALL-080 · Совместимость прогресса** — P0 / E / Всегда / Обновление
  - Хранить версию схемы и функцию миграции.
  - Проверка — Обновиться с предыдущей версии с прогрессом. Ожидается — Сохранены уровни и права.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-081 · Новая зависимость** — P1 / E / Всегда / Обновление
  - Сравнить разрешения и категории данных по версиям.
  - Проверка — Обновить SDK в стенде и сверить декларации с трафиком. Ожидается — Все изменения отражены в заявке.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-082 · Повторная подача** — P1 / E / Всегда / Обновление
  - Связать каждый пункт отказа с исправлением.
  - Проверка — Повторить исходные шаги на целевом клиенте. Ожидается — Есть отдельное доказательство для каждого замечания.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
