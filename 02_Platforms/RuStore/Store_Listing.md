# RuStore · Карточка игры

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Непрозрачная по контуру иконка 512×512 до 3 МБ, PNG/JPG. От 3 кадров на тип. Телефон до 3 МБ, планшет до 5 МБ. ТВ отдельно.

Для каждого устройства сверьте исходные кадры с версией в заявке. Уберите чужие логотипы, неподтверждённые награды и недоступные бонусы. Загружайте материалы после проверки формы в кабинете.

## Проверки площадки

- [ ] **RU-005 · Иконка** — P1 / A / Всегда / Подача
  - Заполнить фон до края.
  - Проверка — Проверить PNG или JPG. Ожидается — 512×512, ≤3 МБ, нет прозрачного контура.
  - Основание — [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · Публикация приложений в RuStore - инструкции и требования.

- [ ] **RU-006 · Кадры** — P1 / A / Всегда / Подача
  - Добавить мобильные кадры и отдельные при заявке ТВ.
  - Проверка — Сосчитать по типам. Ожидается — ≥3 на тип, телефон ≤3 МБ, планшет ≤5 МБ.
  - Основание — [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · Публикация приложений в RuStore - инструкции и требования.

- [ ] **RU-007 · Описание** — P1 / A / Всегда / Подача
  - Удалить неподтверждённые превосходные степени и ссылки на другие магазины.
  - Проверка — Прочитать описание и посмотреть превью. Ожидается — Текст описывает доступные функции.
  - Основание — [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · Модерация в RuStore: требования, сроки и этапы проверки.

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

[Весь маршрут](README.md) · [Реестр с глубиной проверки](Sources.md) · [Чек-лист](Checklist.md)

Коды F и меры предосторожности требуют подтверждения перед запуском. Документы по маршруту — [Ri0](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer) · [Rs0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication) · [Rs1](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab) · [Bg0](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps) · [Rm1](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki) · [Rz0](https://www.rustore.ru/help/developers/faq/monetize/connection-faq) · [Ky0](https://www.rustore.ru/help/legal/devs/developers-offer) · [Rq1](https://www.rustore.ru/help/legal/developers-agreement) · [Ry0](https://www.rustore.ru/help/sdk/pay/migration) · [Rt0](https://www.rustore.ru/help/developers/monetization/sandbox) · [Rb0](https://ads.yandex.com/helpcenter/ru/monetization/app/add)
