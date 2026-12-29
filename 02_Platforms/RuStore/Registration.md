# RuStore · Регистрация и договор

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

RuStore Консоль → тип разработчика → проверка данных → приложение → пакет → информация и декларации → тестовая группа → модерация. Для организаций подготовить КЭП.

Физлицо РФ может зарегистрироваться. Встроенная платёжная монетизация доступна ИП и юрлицам РФ, иностранным компаниям. НПД без ИП в перечне нет.

§6.1 — 15% с учётом услуг платёжных систем. FAQ говорит «от 15%». Для ИП и юрлиц РФ обычно до 15 рабочих дней после периода в рублях по §5.2.

До затрат на интеграцию зафиксируйте владельца, страну банка, форму договора и имя издателя. Сохраните решение о доступе отдельно от факта создания аккаунта.

## Проверки площадки

- [ ] **RU-001 · Право на RuStore Pay** — P0 / A / Покупки / Подача
  - Выбрать подходящий аккаунт для встроенных покупок.
  - Проверка — Сверить статус подключения в разделе компании. Ожидается — Монетизация активна для ИП, юрлица РФ либо допущенной иностранной компании.
  - Основание — [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · Подключение монетизации — вопросы и ответы.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[RuStore Консоль](https://console.rustore.ru/sign-in) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
