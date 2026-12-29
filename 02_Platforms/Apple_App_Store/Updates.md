# Apple App Store · Обновление без потери данных

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление.

Ответ в App Store Connect. Указать путь к товару и тестовым функциям. При споре — App Review Board с доказательствами.

Начните с предыдущей публичной версии. Получите сохранение, измените язык, подготовьте тестовое право. Обновите без удаления, сравните инвентарь и снимок прогресса.

## Проверки площадки

- [ ] **AS-023 · Поэтапное обновление** — P1 / E / Всегда / Обновление
  - При необходимости выбрать phased release и назначить ответственного.
  - Проверка — Проверить возможность паузы и ручного обновления. Ожидается — План учитывает пользователей, обновившихся самостоятельно.
  - Основание — [Ni0](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases) Editor · Release a version update in phases - Update your app - App Store Connect - Help - Apple Developer.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
