# Google Play · Прохождение модерации

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Play Console → личный или корпоративный аккаунт → проверка личности, устройства или организации → запись приложения → декларации → внутренний трек → закрытый тест, если требуется → запрос production.

Новым личным аккаунтам после 13.11.2023 — от 12 участников непрерывно 14 дней и заявка на доступ. Проверка может занять до 7 дней и дольше.

Передать в Play Console package name, трек, код версии и точный текст политики. Спросить о платёжном профиле и географии, не передавая банковские данные в форум.

Повторите путь без ранее выданных разрешений. Приложите короткую инструкцию, локаль, способ попасть на закрытый экран и маршрут к платной функции.

## Проверки площадки

- [ ] **GP-019 · Первый production личного аккаунта** — P0 / A / Всегда / Подача
  - Для аккаунта после 13.11.2023 провести закрытый тест.
  - Проверка — Проверить число непрерывно подписанных участников в конце периода. Ожидается — Минимум 12 за последние 14 дней и предоставлен доступ к production.
  - Основание — [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · App testing requirements for new personal developer accounts - Play Console Help.

## Общие проверки этой сборки

- [ ] **ALL-073 · Версия кандидата** — P0 / E / Всегда / Подача
  - Зафиксировать хэш, версию и окружение.
  - Проверка — Сопоставить тестовый отчёт с загружаемым файлом. Ожидается — Проверен именно подаваемый вариант.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-074 · Доступ проверяющего** — P0 / E / Вход / Подача
  - Создать изолированную демонстрационную учётную запись.
  - Проверка — Пройти вход по инструкции вне сети разработчика. Ожидается — Нет недоступного кода подтверждения или геоблокировки.
  - Основание — [Ad0](https://developer.apple.com/app-store/review/) Editor · App Review - Distribute - Apple Developer.

- [ ] **ALL-075 · Актуальность условий** — P0 / F / Всегда / Подача
  - Записать редакцию правил и сравнить с кабинетом.
  - Проверка — Сверить все обязательные поля и замечания актуальной версии. Ожидается — Условия проверены непосредственно перед подачей.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
