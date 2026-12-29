# RuStore · маршрут выпуска

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Android для РФ с полноценным управлением пальцем. Сначала при наличии Android. Главный риск — проверить статус продавца.

| Решение | Что сделать |
| --- | --- |
| Вход | RuStore Консоль → тип разработчика → проверка данных → приложение → пакет → информация и декларации → тестовая группа → модерация. Для организаций подготовить КЭП. |
| Формат | Подписанный APK либо AAB до 5 ГБ, для AAB каждый сформированный APK тоже до 5 ГБ. Подпись совместима с обновлением. Не предполагать наличие GMS. |
| Реклама | Заявить все SDK и медиаторы. Реклама различима, только в сеансе игры. Для 0+ и 6+ без поведенческой рекламы. |
| РСЯ | Yandex Mobile Ads через ресурс RuStore и отдельные ID. Контакты в карточке нужны для проверки прав. |
| Магазин | RuStore Pay SDK для товаров и подписок. §9.1 охватывает также свои, сторонние и внешние способы. Сверить договор и заявить каждый способ. |
| Россия | Физлицо РФ может зарегистрироваться. Встроенная платёжная монетизация доступна ИП и юрлицам РФ, иностранным компаниям. НПД без ИП в перечне нет. |
| Выплаты и условия | §6.1 — 15% с учётом услуг платёжных систем. FAQ говорит «от 15%». Для ИП и юрлиц РФ обычно до 15 рабочих дней после периода в рублях по §5.2. |
| Проверка | Ориентир до 6 дней. Отвечать в Консоли, приложить проверяемый вход и сценарий. Проверить установку поверх рабочей версии. |
| Материалы | Непрозрачная по контуру иконка 512×512 до 3 МБ, PNG/JPG. От 3 кадров на тип. Телефон до 3 МБ, планшет до 5 МБ. ТВ отдельно. |

Оценка первого переноса — 48–112 ч, повторного — 16–40 ч. Это трудозатраты команды при готовом ядре, без ожидания договоров и ревью.

Разделить Android-сборки по источнику установки. Зарегистрировать продукт и проверить тестового покупателя на телефоне с RuStore. Выдача и завершение операции независимы.

Поставить релиз через RuStore на устройство без Google-сервисов, поверх предыдущей версии. Проверить авторизацию без внешнего мессенджера.

Отправить в Консоль package name, версию, тип аккаунта, статус анкеты и список способов оплаты. Уточнить расчёт комиссии на собственном варианте.

## Материалы

[Проверки](Checklist.md) · [Excel](Checklist.xlsx) · [JSON](Requirements.json) · [Реестр](Sources.md)

[Регистрация и договор](Registration.md) · [Техническая приёмка](Technical_Requirements.md) · [Порядок подключения SDK](SDK_Integration.md) · [Идентификация игрока](Authentication.md) · [Сохранения и восстановление](Save_System.md) · [Пауза и возврат](Lifecycle.md) · [Рекламная интеграция](Advertising.md) · [Магазин и выдача](In_App_Purchases.md) · [События и метрики](Analytics.md) · [Документы и ограничения](Legal_Requirements.md) · [Карточка игры](Store_Listing.md) · [Прохождение модерации](Moderation.md) · [Риск возврата заявки](Common_Rejections.md) · [Проверка кандидата](Testing.md) · [Выпуск](Publishing.md) · [Обновление без потери данных](Updates.md) · [Разбор проблем](Troubleshooting.md) · [Куда обращаться](Contacts.md)

## Основания и дальнейшая проверка

[Ri0 — Как зарегистрировать аккаунт физического лица в RuStore](https://www.rustore.ru/help/developers/developer-account/registration-developer/registration-fl)

[Ri1 — Регистрация разработчиков в RuStore Консоль - юридические и физические лица](https://www.rustore.ru/help/developers/developer-account/registration-developer)

[Rs0 — Публикация приложений в RuStore - инструкции и требования](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication)

[Rs1 — Как загрузить AAB-файлы для публикации](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/app-publication/upload-aab)

[Bg0 — Требования к приложениям в RuStore](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps)

[Rm1 — Модерация в RuStore: требования, сроки и этапы проверки](https://www.rustore.ru/developer/blog/moderaciya-v-rustore-trebovaniya-sroki-i-etapy-proverki)

[Rz0 — Подключение монетизации — вопросы и ответы](https://www.rustore.ru/help/developers/faq/monetize/connection-faq)

[Ky0 — Все условия приема платежей для разработчиков RuStore](https://www.rustore.ru/help/legal/devs/developers-offer)

[Rq1 — Соглашение для разработчиков о распространении программных продуктов в RuStore](https://www.rustore.ru/help/legal/developers-agreement)

[Ry0 — Как перейти на Pay SDK](https://www.rustore.ru/help/sdk/pay/migration)

[Rt0 — Тестовые платежи в RuStore - инструкции и возможности](https://www.rustore.ru/help/developers/monetization/sandbox)

[Rb0 — Добавление приложения | Монетизация | Реклама в мобильных приложениях](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[RuStore Консоль](https://console.rustore.ru/sign-in) · [Ri1](https://www.rustore.ru/help/developers/developer-account/registration-developer)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
