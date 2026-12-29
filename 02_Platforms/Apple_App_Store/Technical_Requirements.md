# Apple App Store · Техническая приёмка

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление.

Снимите размеры архива, распакованных данных и первого сетевого ответа раздельно. Проверьте повторный старт без кэша и на медленной сети.

## Проверки площадки

- [ ] **AS-003 · Инструментарий** — P0 / A / Всегда / Подача
  - Собрать через Xcode ≥26 с iOS 26 SDK или более новым допустимым.
  - Проверка — Проверить метаданные архива. Ожидается — Соблюдён минимум загрузки с 28.04.2026.
  - Основание — [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · SDK minimum requirements - Support - Apple Developer.

- [ ] **AS-004 · Размер приложения** — P1 / A / Всегда / Подача
  - Вынести тяжёлые дополнительные ресурсы в допустимую доставку.
  - Проверка — Посмотреть отчёт загрузки. Ожидается — Для современного iOS распакованное приложение ≤4 ГБ, исполняемый файл в пределах таблицы.
  - Основание — [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · Maximum build file sizes - App uploads - Reference - App Store Connect - Help - Apple Developer.

- [ ] **AS-005 · Самостоятельная ценность** — P0 / A / Всегда / Подача
  - Обеспечить содержательное приложение с полноценной игрой.
  - Проверка — Пройти игру в нативной сборке и проверить интерфейс iOS. Ожидается — Нет пустой обёртки сайта.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §4.2.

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

- [ ] **ALL-026 · Полезная область** — P1 / E / Всегда / Подача
  - Привязать HUD к safe area.
  - Проверка — Открыть на устройстве с вырезом и системной панелью. Ожидается — Кнопки доступны целиком.
  - Основание — [Zo0](https://playwright.dev/docs/emulation) Editor · Emulation | Playwright.

- [ ] **ALL-027 · Изменение окна** — P1 / E / Всегда / Подача
  - Пересчитывать координаты тапов вместе с canvas.
  - Проверка — Изменить ширину и нажать на края кнопок. Ожидается — Позиция ввода совпадает с графикой.
  - Основание — [Zo0](https://playwright.dev/docs/emulation) Editor · Emulation | Playwright.

- [ ] **ALL-028 · Игровой цикл** — P1 / E / Всегда / Подача
  - Показать цель и способ управления до первого обязательного шага.
  - Проверка — С чистого профиля пройти раунд без подсказок автора. Ожидается — Доступен следующий раунд.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-029 · Выход из тупика** — P1 / E / Всегда / Подача
  - Добавить перезапуск или отмену хода.
  - Проверка — Создать проигрыш и повторить попытку. Ожидается — Доступен новый старт без перезагрузки программы.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-030 · Длина перевода** — P2 / E / Всегда / Подача
  - Разрешить перенос и запас для длинных строк.
  - Проверка — Пройти меню с псевдопереводом на треть длиннее. Ожидается — Цена, валюта и действие не обрезаны.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-031 · Доступность цвета** — P3 / E / Всегда / Подача
  - Добавить подписи к цветовым состояниям.
  - Проверка — Просмотреть в оттенках серого. Ожидается — Победа, ошибка и выбор различимы.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
