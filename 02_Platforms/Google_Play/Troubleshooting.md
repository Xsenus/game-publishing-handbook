# Google Play · Разбор проблем

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

На закрытом треке проверить отказ, PENDING, подтверждение после перезапуска и удаление аккаунта. Для РФ отдельно загрузить бесплатный вариант без тупика покупки.

Передать в Play Console package name, трек, код версии и точный текст политики. Спросить о платёжном профиле и географии, не передавая банковские данные в форум.

Если экран пустой, сначала сравните первый сетевой сбой, момент готовности и исключение в логе. При пропавшей покупке начните со статуса транзакции, повторную продажу не предлагайте.

## Проверки площадки

- [ ] **GP-001 · Аккаунт** — P0 / A / Всегда / Подача
  - Завершить верификацию, включая устройство для личного аккаунта по требованию.
  - Проверка — Открыть список задач Play Console. Ожидается — Нет нерешённых блокировок публикации.
  - Основание — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · Get started with Play Console - Play Console Help.

- [ ] **GP-002 · Страна банка** — P0 / A / Покупки / Подача
  - Выключить продажи Google при счёте выплат в РФ.
  - Проверка — Сверить страну банка платёжного профиля. Ожидается — Нет модели дохода Play Billing с выплатами на российский счёт.
  - Основание — [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · Suspension of seller services in Russia - Play Console Help.

- [ ] **GP-003 · Целевая версия Android** — P0 / A / Всегда / Подача
  - Для новой телефонной игры или обновления собрать targetSdk ≥36.
  - Проверка — Сверить манифест итогового AAB. Ожидается — Требование с 31.08.2026 соблюдено.
  - Основание — [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · Target API level requirements for Google Play apps - Play Console Help.

- [ ] **GP-004 · Подпись Play** — P0 / A / Всегда / Подача
  - Подготовить подписанный bundle и Play App Signing для нового приложения.
  - Проверка — Сравнить сертификат поставляемой сборки с регистрациями API. Ожидается — Приложение из тестового трека запускается.
  - Основание — [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · Use Play App Signing - Play Console Help.

- [ ] **GP-006 · Нативные библиотеки** — P0 / A / Всегда / Подача
  - Для 64-битных устройств проверить 16 КБ во всех .so, включая движок и SDK.
  - Проверка — Запустить на Android с 16 КБ и проверить выравнивание. Ожидается — Нет несовместимых библиотек.
  - Основание — [Gn0](https://developer.android.com/guide/practices/page-sizes) · Support 16 KB page sizes  |  Compatibility  |  Android Developers.

- [ ] **GP-007 · Data safety** — P0 / A / Всегда / Подача
  - Заполнить сведения о сборе, передаче и удалении с учётом SDK.
  - Проверка — Сопоставить форму с трафиком и политикой. Ожидается — Нет нераскрытой категории данных.
  - Основание — [Bn0](https://support.google.com/googleplay/android-developer/answer/10144311) · User Data - Play Console Help.

- [ ] **GP-008 · Удаление аккаунта** — P0 / A / Вход / Подача
  - При создании аккаунта предоставить путь внутри игры и внешний веб-ресурс.
  - Проверка — Отправить запрос обоими способами в тестовой среде. Ожидается — Запрос доступен без установленной игры и из игры.
  - Основание — [Gd0](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en-en) · Understanding Google Play’s app account deletion requirements - Play Console Help.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
