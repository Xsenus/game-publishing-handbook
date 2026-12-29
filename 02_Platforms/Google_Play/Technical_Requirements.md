# Google Play · Техническая приёмка

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Подписанный AAB, Play App Signing, зарегистрированный пакет. Для новых игр и обновлений на телефонах target API ≥36. Сжатый базовый модуль ≤500 МБ, install-time суммарно ≤4 ГБ. Проверить 16 КБ для нативных библиотек.

Снимите размеры архива, распакованных данных и первого сетевого ответа раздельно. Проверьте повторный старт без кэша и на медленной сети.

## Проверки площадки

- [ ] **GP-003 · Целевая версия Android** — P0 / A / Всегда / Подача
  - Для новой телефонной игры или обновления собрать targetSdk ≥36.
  - Проверка — Сверить манифест итогового AAB. Ожидается — Требование с 31.08.2026 соблюдено.
  - Основание — [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · Target API level requirements for Google Play apps - Play Console Help.

- [ ] **GP-004 · Подпись Play** — P0 / A / Всегда / Подача
  - Подготовить подписанный bundle и Play App Signing для нового приложения.
  - Проверка — Сравнить сертификат поставляемой сборки с регистрациями API. Ожидается — Приложение из тестового трека запускается.
  - Основание — [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · Use Play App Signing - Play Console Help.

- [ ] **GP-005 · Размеры Play** — P1 / A / Всегда / Подача
  - Разнести ассеты по пакетам при необходимости.
  - Проверка — Проверить расчёт сжатого размера для целевых устройств. Ожидается — Базовый и каждый feature ≤500 МБ, модули и install-time вместе ≤4 ГБ, до 100 asset packs по ≤1,5 ГБ.
  - Основание — [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · Optimize your app’s size and stay within Google Play app size limits - Play Console Help.

- [ ] **GP-006 · Нативные библиотеки** — P0 / A / Всегда / Подача
  - Для 64-битных устройств проверить 16 КБ во всех .so, включая движок и SDK.
  - Проверка — Запустить на Android с 16 КБ и проверить выравнивание. Ожидается — Нет несовместимых библиотек.
  - Основание — [Gn0](https://developer.android.com/guide/practices/page-sizes) · Support 16 KB page sizes  |  Compatibility  |  Android Developers.

- [ ] **GP-022 · Регистрация пакета** — P0 / A / Всегда / Подача
  - Подтвердить регистрацию каждого package name в Android developer verification.
  - Проверка — Проверить автоматическую регистрацию и при необходимости пройти ручную. Ожидается — Пакет зарегистрирован и связан с ключами.
  - Основание — [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · Registering Play package names.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
