# RuStore · Риск возврата заявки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Поставить релиз через RuStore на устройство без Google-сервисов, поверх предыдущей версии. Проверить авторизацию без внешнего мессенджера.

Ориентир до 6 дней. Отвечать в Консоли, приложить проверяемый вход и сценарий. Проверить установку поверх рабочей версии.

Это контрольные сценарии, статистика частоты отсутствует. Для каждого найденного дефекта запишите точку отказа и ID правила, сверяйте исходную и исправленную версии на одном клиенте.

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

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
