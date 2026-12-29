# Apple App Store · Риск возврата заявки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

В TestFlight пройти вход, отказ ATT, восстановление, отмену подписки и удаление аккаунта. Показать модератору уникальный игровой цикл.

Ответ в App Store Connect. Указать путь к товару и тестовым функциям. При споре — App Review Board с доказательствами.

Это контрольные сценарии, статистика частоты отсутствует. Для каждого найденного дефекта запишите точку отказа и ID правила, сверяйте исходную и исправленную версии на одном клиенте.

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

- [ ] **ALL-070 · Честная демонстрация** — P1 / E / Всегда / Подача
  - Снимать релизную сборку без макетов.
  - Проверка — Повторить действия со всех ключевых кадров. Ожидается — Механики присутствуют в этой версии.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-071 · Контакты** — P1 / E / Всегда / Подача
  - Указать рабочий адрес поддержки и политику.
  - Проверка — Открыть ссылки без авторизации. Ожидается — Доступна содержательная страница.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-072 · Локализации** — P1 / E / Всегда / Подача
  - Отделить переводы карточки и игры по версиям.
  - Проверка — Сопоставить каждую заявленную локаль и меню. Ожидается — Нет обещаний отсутствующих переводов.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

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
