# Google Play · Обновление без потери данных

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный AAB, Play App Signing, зарегистрированный пакет. Для новых игр и обновлений на телефонах target API ≥36. Сжатый базовый модуль ≤500 МБ, install-time суммарно ≤4 ГБ. Проверить 16 КБ для нативных библиотек.

Новым личным аккаунтам после 13.11.2023 — от 12 участников непрерывно 14 дней и заявка на доступ. Проверка может занять до 7 дней и дольше.

Начните с предыдущей публичной версии. Получите сохранение, измените язык, подготовьте тестовое право. Обновите без удаления, сравните инвентарь и снимок прогресса.

## Проверки площадки

- [ ] **GP-021 · Контроль раскатки** — P1 / E / Всегда / Обновление
  - Для обновления задать долю rollout и критерий остановки.
  - Проверка — Проверить доступность halt и готовность исправления. Ожидается — Можно остановить расширение и выпустить более высокий versionCode.
  - Основание — [Nr0](https://developers.google.com/android-publisher/tracks) Editor · APKs and Tracks  |  Google Play Developer API  |  Google for Developers.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
