# Google Play · Выпуск

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Play Console → личный или корпоративный аккаунт → проверка личности, устройства или организации → запись приложения → декларации → внутренний трек → закрытый тест, если требуется → запрос production.

Новым личным аккаунтам после 13.11.2023 — от 12 участников непрерывно 14 дней и заявка на доступ. Проверка может занять до 7 дней и дольше.

Иконка 512×512 PNG до 1024 КБ, промографика 1024×500, для телефона 2–8 снимков по 320–3840 px на сторону. Проверить требования конкретных форм-факторов.

Зафиксируйте контрольную сумму, страну доступа, дату, владельца и способ остановки распространения. После публикации повторите проверку с реальной витрины.

## Проверки площадки

- [ ] **GP-020 · Окно запуска** — P1 / E / Всегда / Выпуск
  - Учесть обработку от нескольких часов до семи дней или дольше.
  - Проверка — Проверить режим управляемой публикации и статус изменений. Ожидается — Нет обещания даты до принятия.
  - Основание — [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) Editor · Control when app changes are reviewed and published - Play Console Help.

## Общие проверки этой сборки

- [ ] **ALL-076 · Управление выпуском** — P0 / E / Всегда / Выпуск
  - Выбрать окно публикации либо автоматическое размещение.
  - Проверка — Проверить переключатель и владельца релиза перед подачей. Ожидается — Сценарий выпуска соответствует принятому решению.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-077 · Аварийное отключение** — P1 / E / Всегда / Выпуск
  - Запланировать исправляющую сборку и допустимое отключение сбойной функции.
  - Проверка — На стенде выключить проблемный формат. Ожидается — Остаётся рабочий игровой цикл без потери данных.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-078 · Наблюдение** — P1 / E / Всегда / После
  - Настроить отчёты об ошибках запуска и успешной игре.
  - Проверка — Сравнить новую версию с предыдущей по платформе. Ожидается — Выбросы видны ответственному.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-079 · Сверка выручки** — P1 / E / Есть монетизация / После
  - Сопоставлять отчёт, возвраты и журнал выдач.
  - Проверка — Сравнить платёжные ID за закрытый период. Ожидается — Необъяснённых расхождений нет.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
