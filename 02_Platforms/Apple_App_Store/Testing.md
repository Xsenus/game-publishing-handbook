# Apple App Store · Проверка кандидата

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление.

В TestFlight пройти вход, отказ ATT, восстановление, отмену подписки и удаление аккаунта. Показать модератору уникальный игровой цикл.

Проверяйте именно подаваемый файл с теми же флагами и сервером. Сначала пройдите от установки до второго запуска, затем потерю сети и очистку локального состояния.

## Проверки площадки

- [ ] **AS-001 · Владелец Apple** — P0 / A / Всегда / Подача
  - Проверить членство и для организации полномочия и D-U-N-S при применимости.
  - Проверка — Открыть Membership и договоры. Ожидается — Членство и права отправки действуют.
  - Основание — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · Enrollment - Membership - Account - Help - Apple Developer.

- [ ] **AS-002 · Банк** — P0 / F / Покупки / Подача
  - Завершить Paid Apps Agreement, налоговые формы и проверку банка.
  - Проверка — Сверить статус в App Store Connect. Ожидается — Нет нерешённой неопределённости по получению средств.
  - Основание — [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · Overview of receiving payments - Getting paid - App Store Connect - Help - Apple Developer.

- [ ] **AS-003 · Инструментарий** — P0 / A / Всегда / Подача
  - Собрать через Xcode ≥26 с iOS 26 SDK или более новым допустимым.
  - Проверка — Проверить метаданные архива. Ожидается — Соблюдён минимум загрузки с 28.04.2026.
  - Основание — [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · SDK minimum requirements - Support - Apple Developer.

- [ ] **AS-005 · Самостоятельная ценность** — P0 / A / Всегда / Подача
  - Обеспечить содержательное приложение с полноценной игрой.
  - Проверка — Пройти игру в нативной сборке и проверить интерфейс iOS. Ожидается — Нет пустой обёртки сайта.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §4.2.

- [ ] **AS-006 · Повторы** — P0 / A / Всегда / Подача
  - Не выпускать одинаковые приложения со сменой оформления.
  - Проверка — Сопоставить сборку с остальными играми владельца. Ожидается — Отличия можно показать игровыми действиями.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §4.3.

- [ ] **AS-008 · Удаление учётной записи** — P0 / A / Вход / Подача
  - Если есть создание, дать инициировать полное удаление из приложения.
  - Проверка — Пройти путь на тестовой учётной записи. Ожидается — Доступно удаление, временной деактивации недостаточно.
  - Основание — [Ik0](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) · 5.1.1(v) - Offering account deletion in your app - Guideline reference - App Review - Help - Apple Developer.

- [ ] **AS-009 · App Privacy** — P0 / A / Всегда / Подача
  - Раскрыть категории и цели данных всех SDK.
  - Проверка — Сопоставить сетевой журнал с формой. Ожидается — Декларация не занижает сбор и трекинг.
  - Основание — [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · User Privacy and Data Use - Support - Apple Developer.

## Общие проверки этой сборки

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

- [ ] **ALL-076 · Управление выпуском** — P0 / E / Всегда / Выпуск
  - Выбрать окно публикации либо автоматическое размещение.
  - Проверка — Проверить переключатель и владельца релиза перед подачей. Ожидается — Сценарий выпуска соответствует принятому решению.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-077 · Аварийное отключение** — P1 / E / Всегда / Выпуск
  - Запланировать исправляющую сборку и допустимое отключение сбойной функции.
  - Проверка — На стенде выключить проблемный формат. Ожидается — Остаётся рабочий игровой цикл без потери данных.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
