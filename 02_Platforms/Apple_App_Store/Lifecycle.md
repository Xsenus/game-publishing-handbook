# Apple App Store · Пауза и возврат

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Создать Bundle ID, проверить entitlement и StoreKit в Sandbox. Запустить получение обновлений транзакций, восстановить права, завершить доставленную операцию.

В TestFlight пройти вход, отказ ATT, восстановление, отмену подписки и удаление аккаунта. Показать модератору уникальный игровой цикл.

Введите независимые причины паузы. Закрытие рекламы снимает только её собственную причину. После возврата перепроверьте активное окно, настройки звука и разрешение ввода.

## Общие проверки этой сборки

- [ ] **ALL-032 · Скрытие игры** — P0 / E / Всегда / Подача
  - Установить причину паузы при уходе в фон.
  - Проверка — Свернуть во время раунда и подождать. Ожидается — Локальный счётчик раунда не меняется, сетевое время сверяется с сервером.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-033 · Восстановление звука** — P1 / E / Всегда / Подача
  - Хранить пользовательский mute независимо от фокуса.
  - Проверка — Отключить музыку и вернуться из фона. Ожидается — Звук не включён принудительно.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-034 · Наложенная пауза** — P1 / E / Всегда / Подача
  - Отдельно учитывать меню, фон, рекламу и оплату.
  - Проверка — Снять фоновую паузу поверх меню. Ожидается — До закрытия меню игра стоит.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-035 · Повтор событий** — P1 / E / Всегда / Подача
  - Сделать обработку событий идемпотентной.
  - Проверка — Дважды послать событие resume. Ожидается — Активен один цикл обновления.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
