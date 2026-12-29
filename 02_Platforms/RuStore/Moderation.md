# RuStore · Прохождение модерации

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

RuStore Консоль → тип разработчика → проверка данных → приложение → пакет → информация и декларации → тестовая группа → модерация. Для организаций подготовить КЭП.

Ориентир до 6 дней. Отвечать в Консоли, приложить проверяемый вход и сценарий. Проверить установку поверх рабочей версии.

Отправить в Консоль package name, версию, тип аккаунта, статус анкеты и список способов оплаты. Уточнить расчёт комиссии на собственном варианте.

Повторите путь без ранее выданных разрешений. Приложите короткую инструкцию, локаль, способ попасть на закрытый экран и маршрут к платной функции.

## Проверки площадки

- [ ] **RU-021 · Ограниченный доступ** — P0 / A / Всегда / Подача
  - При наличии ограничений приложить тестовый аккаунт или деморежим.
  - Проверка — Повторить инструкцию на чистом телефоне. Ожидается — Все функции для проверки доступны.
  - Основание — [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · §8.5.

## Общие проверки этой сборки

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
