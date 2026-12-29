# Apple App Store · Порядок подключения SDK

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление.

Создать Bundle ID, проверить entitlement и StoreKit в Sandbox. Запустить получение обновлений транзакций, восстановить права, завершить доставленную операцию.

Сверьте версию с кабинетом и зафиксируйте ссылку на выпуск. На отказе инициализации отключите зависимую функцию и предложите повтор без повторной подписки на события.

## Проверки площадки

- [ ] **AS-003 · Инструментарий** — P0 / A / Всегда / Подача
  - Собрать через Xcode ≥26 с iOS 26 SDK или более новым допустимым.
  - Проверка — Проверить метаданные архива. Ожидается — Соблюдён минимум загрузки с 28.04.2026.
  - Основание — [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · SDK minimum requirements - Support - Apple Developer.

- [ ] **AS-004 · Размер приложения** — P1 / A / Всегда / Подача
  - Вынести тяжёлые дополнительные ресурсы в допустимую доставку.
  - Проверка — Посмотреть отчёт загрузки. Ожидается — Для современного iOS распакованное приложение ≤4 ГБ, исполняемый файл в пределах таблицы.
  - Основание — [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · Maximum build file sizes - App uploads - Reference - App Store Connect - Help - Apple Developer.

- [ ] **AS-024 · Минимальная версия iOS** — P0 / A / Всегда / Подача
  - Установить для iOS и iPadOS deployment target не ниже 13.
  - Проверка — Прочесть MinimumOSVersion в архиве. Ожидается — Минимальная ОС ≥13, требование к SDK проверено отдельно.
  - Основание — [Amn](https://developer.apple.com/support/upcoming-requirements/) · Upcoming Requirements — Apple.

## Общие проверки этой сборки

- [ ] **ALL-021 · Изоляция каналов** — P0 / E / Всегда / Подача
  - Собирать по белому списку зависимостей.
  - Проверка — Сравнить манифест сборки с целевым профилем. Ожидается — Нет чужих SDK, адресов оплат или тестовых блоков.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-022 · Чистый запуск** — P0 / E / Всегда / Подача
  - Показывать загрузку и тайм-аут с повтором.
  - Проверка — Очистить тестовый профиль и открыть сборку дважды. Ожидается — Главный экран доступен и получает ввод.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-023 · Недоступность сервиса** — P1 / E / Всегда / Подача
  - Ограничить ожидание необязательной аналитики.
  - Проверка — В стенде заставить аналитику не отвечать. Ожидается — Игра не ждёт аналитику бесконечно.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-024 · Скорость запуска** — P2 / E / Всегда / Подача
  - Задать бюджет времени до первого действия для устройства.
  - Проверка — Сравнить p75 холодного старта на той же сети с бюджетом. Ожидается — Время укладывается в зафиксированную цель.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-025 · Память** — P2 / E / Всегда / Подача
  - Освобождать ресурсы сцены и слушатели.
  - Проверка — Повторить переходы между сценами 20 раз. Ожидается — Нет устойчивого роста удержанных ресурсов после прогрева.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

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
