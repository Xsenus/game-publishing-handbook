# Google Play · Риск возврата заявки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

На закрытом треке проверить отказ, PENDING, подтверждение после перезапуска и удаление аккаунта. Для РФ отдельно загрузить бесплатный вариант без тупика покупки.

Новым личным аккаунтам после 13.11.2023 — от 12 участников непрерывно 14 дней и заявка на доступ. Проверка может занять до 7 дней и дольше.

Это контрольные сценарии, статистика частоты отсутствует. Для каждого найденного дефекта запишите точку отказа и ID правила, сверяйте исходную и исправленную версии на одном клиенте.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
