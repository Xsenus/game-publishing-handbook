# Apple App Store · Прохождение модерации

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Apple Developer Program → individual либо organization → соглашения, налоги и банк → Bundle ID → App Store Connect → TestFlight → App Review с демонстрационным доступом → выбор выпуска.

Ответ в App Store Connect. Указать путь к товару и тестовым функциям. При споре — App Review Board с доказательствами.

Ответить в App Store Connect на конкретный пункт. При сохранении разногласий обратиться в App Review Board. Отдельно проверить доступ к банковской форме.

Повторите путь без ранее выданных разрешений. Приложите короткую инструкцию, локаль, способ попасть на закрытый экран и маршрут к платной функции.

## Проверки площадки

- [ ] **AS-006 · Повторы** — P0 / A / Всегда / Подача
  - Не выпускать одинаковые приложения со сменой оформления.
  - Проверка — Сопоставить сборку с остальными играми владельца. Ожидается — Отличия можно показать игровыми действиями.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §4.3.

- [ ] **AS-022 · Полнота** — P0 / A / Всегда / Подача
  - Включить доступный сервер и дать инструкции ко всем скрытым функциям.
  - Проверка — Запустить на чистом устройстве по Notes for Review. Ожидается — Нет заглушек и закрытых экранов.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §2.1.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
