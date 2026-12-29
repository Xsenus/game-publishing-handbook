# Apple App Store · Идентификация игрока

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Создать Bundle ID, проверить entitlement и StoreKit в Sandbox. Запустить получение обновлений транзакций, восстановить права, завершить доставленную операцию.

Связывайте локальную запись с подтверждённой парой «провайдер + внешний ID». Не переносите платные права с гостевого устройства автоматически. Убедитесь, что отказ от необязательного входа не уничтожает прогресс.

## Проверки площадки

- [ ] **AS-007 · Внешний вход** — P1 / A / Вход / Подача
  - При входе через соцсеть в основной аккаунт проверить необходимость эквивалентного приватного входа.
  - Проверка — Сопоставить условия исключений с реализацией. Ожидается — Альтернатива соответствует §4.8 либо исключение обосновано.
  - Основание — [A0](https://developer.apple.com/app-store/review/guidelines/) · §4.8.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ae0](https://developer.apple.com/help/account/membership/program-enrollment) · [Zb0](https://developer.apple.com/programs/whats-included/) · [Ab0](https://support.apple.com/en-gb/126891) · [As0](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/) · [Amn](https://developer.apple.com/support/upcoming-requirements/) · [A0](https://developer.apple.com/app-store/review/guidelines/) · [At0](https://developer.apple.com/support/user-privacy-and-data-use/) · [Ai0](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications) · [Ad0](https://developer.apple.com/app-store/review/) · [Up0](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments) · [Um0](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/) · [Zq0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight) · [Ju1](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
