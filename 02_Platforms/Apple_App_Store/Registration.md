# Apple App Store · Регистрация и договор

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Apple Developer Program → individual либо organization → соглашения, налоги и банк → Bundle ID → App Store Connect → TestFlight → App Review с демонстрационным доступом → выбор выпуска.

Оплата членства и получение средств на конкретный банк РФ не подтверждены. В РФ с 01.04.2026 покупки ограничены оставшимся балансом, проверить возможность погашения имеющихся кодов.

$99 в год либо местная цена. Обычная комиссия 30%, для участников Small Business и соответствующих подписок 15%. При выполнении условий выплаты до 45 дней после фискального месяца.

До затрат на интеграцию зафиксируйте владельца, страну банка, форму договора и имя издателя. Сохраните решение о доступе отдельно от факта создания аккаунта.

## Проверки площадки

- [ ] **AS-001 · Владелец Apple** — P0 / A / Всегда / Подача
  - Проверить членство и для организации полномочия и D-U-N-S при применимости.
  - Проверка — Открыть Membership и договоры. Ожидается — Членство и права отправки действуют.
  - Основание — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · Enrollment - Membership - Account - Help - Apple Developer.

- [ ] **AS-002 · Банк** — P0 / F / Покупки / Подача
  - Завершить Paid Apps Agreement, налоговые формы и проверку банка.
  - Проверка — Сверить статус в App Store Connect. Ожидается — Нет нерешённой неопределённости по получению средств.
  - Основание — [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · Overview of receiving payments - Getting paid - App Store Connect - Help - Apple Developer.

## Общие проверки этой сборки

- [ ] **ALL-001 · Целевые клиенты** — P0 / E / Всегда / Подача
  - Зафиксировать версии ОС и каналы в профиле релиза.
  - Проверка — Сравнить с доступными устройствами и географией карточки. Ожидается — Каждая заявленная среда имеет тест и исполнителя.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-002 · Регистрация** — P0 / F / Всегда / Подача
  - Определить реального владельца и проверить документы в кабинете.
  - Проверка — Сверить страну, тип организации, права на продукт и роли в консоли. Ожидается — Заявка разрешена выбранному владельцу.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-003 · Получатель дохода** — P0 / F / Есть монетизация / Подача
  - Запросить условия для получателя и его банка.
  - Проверка — Сопоставить контрагента, валюту, порог, срок и доступный платёжный канал. Ожидается — Подтверждение приложено к проверке.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-004 · Экономика** — P1 / E / Есть монетизация / Подача
  - Разделить начисления, удержания и поступления.
  - Проверка — Сверить один отчёт с договором и формулой. Ожидается — Нет двойного списания комиссии.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-005 · Эксклюзивность** — P1 / E / Всегда / Подача
  - Составить матрицу прав по территории и каналам.
  - Проверка — Прочитать исключения издателя для web, социальных сетей и магазинов. Ожидается — Есть право выпуска в каждом заявленном канале.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[App Store Connect](https://appstoreconnect.apple.com/) · [Ae0](https://developer.apple.com/help/account/membership/program-enrollment)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
