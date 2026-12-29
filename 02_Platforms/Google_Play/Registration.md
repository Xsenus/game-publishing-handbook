# Google Play · Регистрация и договор

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Play Console → личный или корпоративный аккаунт → проверка личности, устройства или организации → запись приложения → декларации → внутренний трек → закрытый тест, если требуется → запрос production.

Russia указана в таблице регистрации. Платёж за регистрацию и KYC проверить отдельно. В РФ и Беларуси загрузка платных игр и их обновлений заблокирована. С российским счётом выплат сервис продавца приостановлен глобально с 26.12.2024.

$25 разово. Комиссия зависит от рынка, программы, способа оплаты и даты установки. Доход от Play Billing на счёт РФ не закладывать.

До затрат на интеграцию зафиксируйте владельца, страну банка, форму договора и имя издателя. Сохраните решение о доступе отдельно от факта создания аккаунта.

## Проверки площадки

- [ ] **GP-001 · Аккаунт** — P0 / A / Всегда / Подача
  - Завершить верификацию, включая устройство для личного аккаунта по требованию.
  - Проверка — Открыть список задач Play Console. Ожидается — Нет нерешённых блокировок публикации.
  - Основание — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · Get started with Play Console - Play Console Help.

- [ ] **GP-002 · Страна банка** — P0 / A / Покупки / Подача
  - Выключить продажи Google при счёте выплат в РФ.
  - Проверка — Сверить страну банка платёжного профиля. Ожидается — Нет модели дохода Play Billing с выплатами на российский счёт.
  - Основание — [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · Suspension of seller services in Russia - Play Console Help.

- [ ] **GP-024 · Платная загрузка в РФ и Беларуси** — P0 / A / Всегда / Подача
  - Проверить бесплатность загрузки для этих рынков или исключить их из плана платной игры.
  - Проверка — Сверить цены и выбранные страны. Ожидается — Нет расчёта на загрузки платной версии и её обновлений в этих странах.
  - Основание — [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · Changes to Google Play's billing system for users in Russia and Belarus - Play Console Help.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[Google Play Console](https://play.google.com/console/) · [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
