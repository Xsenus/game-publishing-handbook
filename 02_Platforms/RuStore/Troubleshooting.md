# RuStore · Разбор проблем

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Поставить релиз через RuStore на устройство без Google-сервисов, поверх предыдущей версии. Проверить авторизацию без внешнего мессенджера.

Отправить в Консоль package name, версию, тип аккаунта, статус анкеты и список способов оплаты. Уточнить расчёт комиссии на собственном варианте.

Если экран пустой, сначала сравните первый сетевой сбой, момент готовности и исключение в логе. При пропавшей покупке начните со статуса транзакции, повторную продажу не предлагайте.

## Проверки площадки

- [ ] **RU-001 · Право на RuStore Pay** — P0 / A / Покупки / Подача
  - Выбрать подходящий аккаунт для встроенных покупок.
  - Проверка — Сверить статус подключения в разделе компании. Ожидается — Монетизация активна для ИП, юрлица РФ либо допущенной иностранной компании.
  - Основание — [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · Подключение монетизации — вопросы и ответы.

- [ ] **RU-002 · Размер файла** — P0 / A / Всегда / Подача
  - Сформировать релизный APK или AAB.
  - Проверка — Измерить размер каждого пакета. Ожидается — Пакет ≤5 ГБ.
  - Основание — [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · Публикация приложений в RuStore - инструкции и требования.

- [ ] **RU-003 · Доставка AAB** — P0 / A / Всегда / Подача
  - Проверить собранные варианты APK.
  - Проверка — Установить тестовый вариант из консоли. Ожидается — Каждый APK не более 5 ГБ.
  - Основание — [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · Как загрузить AAB-файлы для публикации.

- [ ] **RU-008 · Декларация** — P0 / A / Реклама / Подача
  - Внести SDK, сети, медиаторы и сервисы передачи данных в консоль.
  - Проверка — Сравнить с финальным списком зависимостей. Ожидается — Совпадают и транзитивные сети.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §9.4.

- [ ] **RU-009 · Разделение** — P0 / A / Реклама / Подача
  - Пометить рекламу и отделить от UI.
  - Проверка — Проверить соседние кнопки и экран блокировки. Ожидается — Нет случайного клика и показа вне сессии.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §9.5.

- [ ] **RU-010 · Закрытие** — P0 / A / Реклама / Подача
  - Не заставлять игрока переходить на сайт.
  - Проверка — Закрыть полноэкранный тестовый показ. Ожидается — Закрытие возможно без перехода.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §9.6.

- [ ] **RU-011 · Возраст 0+ и 6+** — P0 / A / Реклама / Подача
  - Отключить поведенческую рекламу для этих категорий.
  - Проверка — Сверить рейтинг с конфигурацией всех сетей. Ожидается — Профилирование в данных категориях выключено.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §9.7.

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

- [ ] **ALL-078 · Наблюдение** — P1 / E / Всегда / После
  - Настроить отчёты об ошибках запуска и успешной игре.
  - Проверка — Сравнить новую версию с предыдущей по платформе. Ожидается — Выбросы видны ответственному.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-079 · Сверка выручки** — P1 / E / Есть монетизация / После
  - Сопоставлять отчёт, возвраты и журнал выдач.
  - Проверка — Сравнить платёжные ID за закрытый период. Ожидается — Необъяснённых расхождений нет.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
