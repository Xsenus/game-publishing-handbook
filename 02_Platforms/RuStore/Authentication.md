# RuStore · Идентификация игрока

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Разделить Android-сборки по источнику установки. Зарегистрировать продукт и проверить тестового покупателя на телефоне с RuStore. Выдача и завершение операции независимы.

Связывайте локальную запись с подтверждённой парой «провайдер + внешний ID». Не переносите платные права с гостевого устройства автоматически. Убедитесь, что отказ от необязательного входа не уничтожает прогресс.

## Проверки площадки

- [ ] **RU-020 · Вход внутри игры** — P0 / A / Вход / Подача
  - Дать способ входа без сторонних ресурсов.
  - Проверка — Пройти авторизацию без внешнего мессенджера. Ожидается — Вход работает и у проверяющего.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §8.5.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
