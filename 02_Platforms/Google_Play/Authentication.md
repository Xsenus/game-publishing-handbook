# Google Play · Идентификация игрока

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Выбрать подписанный пакет конкретного трека. Зарегистрировать имя пакета, сопоставить каталог Play с тестовыми аккаунтами, восстановить операции при возврате.

Связывайте локальную запись с подтверждённой парой «провайдер + внешний ID». Не переносите платные права с гостевого устройства автоматически. Убедитесь, что отказ от необязательного входа не уничтожает прогресс.

## Общие проверки этой сборки

- [ ] **ALL-036 · Прогресс** — P0 / E / Всегда / Подача
  - Сохранять контрольную точку при изменении.
  - Проверка — Пройти уровень, немедленно закрыть и открыть. Ожидается — Последний результат доступен.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-037 · Ошибка записи** — P1 / E / Всегда / Подача
  - Сохранять предыдущую валидную ревизию.
  - Проверка — Эмулировать исчерпание квоты хранилища. Ожидается — Есть сообщение или повтор, старая копия цела.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-038 · Смена игрока** — P0 / E / Вход / Подача
  - Разнести кэш по проекту, сети и ID.
  - Проверка — Выйти из A и войти в B. Ожидается — Данные A не показаны B.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-039 · Отказ от входа** — P1 / E / Вход / Подача
  - Обработать закрытие диалога.
  - Проверка — Нажать отмену на экране аккаунта. Ожидается — Возврат к допустимому экрану без цикла входа.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-040 · Конфликт двух устройств** — P0 / E / Сервер / Подача
  - Сравнивать версии сохранений на сервере.
  - Проверка — Отправить старую ревизию после новой. Ожидается — Нет тихой перезаписи прогресса.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-041 · Повторное подключение** — P0 / E / Сервер / Подача
  - Восстанавливать незавершённую очередь сохранений.
  - Проверка — Отключить связь, сохранить, вернуть сеть. Ожидается — Изменения отправлены единожды.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-042 · Переподключение к матчу** — P1 / E / Мультиплеер / Подача
  - Получать снимок состояния от сервера.
  - Проверка — Потерять сеть во время хода и вернуться. Ожидается — Не создан второй игрок или ход.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

- [ ] **ALL-043 · Пустая очередь** — P1 / E / Мультиплеер / Подача
  - Задать выход из поиска матча.
  - Проверка — Отменить поиск на новом аккаунте. Ожидается — Доступны меню и повтор поиска.
  - Основание — Editor · Инженерный регламент и сценарные оценки. См. 00_Research/Research_Methodology.md.

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) · [Gx0](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2) · [G0](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3) · [G1](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [Gpk](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en) · [Ga0](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe) · [Gt0](https://support.google.com/googleplay/android-developer/answer/14151465) · [Gs0](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115) · [Ul0](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en) · [Gn0](https://developer.android.com/guide/practices/page-sizes) · [Bo0](https://support.google.com/googleplay/android-developer/answer/9842756) · [Gm0](https://support.google.com/publisherpolicies/answer/15766875?hl=en) · [Gp0](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) · [Gf0](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
