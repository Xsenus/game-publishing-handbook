# Google Play · Пауза и возврат

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Выбрать подписанный пакет конкретного трека. Зарегистрировать имя пакета, сопоставить каталог Play с тестовыми аккаунтами, восстановить операции при возврате.

На закрытом треке проверить отказ, PENDING, подтверждение после перезапуска и удаление аккаунта. Для РФ отдельно загрузить бесплатный вариант без тупика покупки.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
