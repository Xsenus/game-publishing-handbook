# Google Play · маршрут выпуска

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Бесплатный Android и зарубежная версия при подтверждённой схеме. Международный этап. Главный риск — стоп для play billing со счётом рф.

| Решение | Что сделать |
| --- | --- |
| Вход | Play Console → личный или корпоративный аккаунт → проверка личности, устройства или организации → запись приложения → декларации → внутренний трек → закрытый тест, если требуется → запрос production. |
| Формат | Подписанный AAB, Play App Signing, зарегистрированный пакет. Для новых игр и обновлений на телефонах target API ≥36. Сжатый базовый модуль ≤500 МБ, install-time суммарно ≤4 ГБ. Проверить 16 КБ для нативных библиотек. |
| Реклама | Политика Ads, корректная маркировка и возраст. Спрос AdMob для РФ приостановлен, российские аккаунты издателей ограничены. |
| РСЯ | Ресурс Google Play поддерживает Yandex Mobile Ads. Сверить SDK, Data safety, возраст и условия каждого региона. |
| Магазин | Обычно Play Billing. Для платежей от пользователей в РФ действует исключение из требования использования биллинга. Оно не распространяется автоматически на другие страны. |
| Россия | Russia указана в таблице регистрации. Платёж за регистрацию и KYC проверить отдельно. В РФ и Беларуси загрузка платных игр и их обновлений заблокирована. С российским счётом выплат сервис продавца приостановлен глобально с 26.12.2024. |
| Выплаты и условия | $25 разово. Комиссия зависит от рынка, программы, способа оплаты и даты установки. Доход от Play Billing на счёт РФ не закладывать. |
| Проверка | Новым личным аккаунтам после 13.11.2023 — от 12 участников непрерывно 14 дней и заявка на доступ. Проверка может занять до 7 дней и дольше. |
| Материалы | Иконка 512×512 PNG до 1024 КБ, промографика 1024×500, для телефона 2–8 снимков по 320–3840 px на сторону. Проверить требования конкретных форм-факторов. |

Оценка первого переноса — 40–104 ч, повторного — 16–40 ч. Это трудозатраты команды при готовом ядре, без ожидания договоров и ревью.

Выбрать подписанный пакет конкретного трека. Зарегистрировать имя пакета, сопоставить каталог Play с тестовыми аккаунтами, восстановить операции при возврате.

На закрытом треке проверить отказ, PENDING, подтверждение после перезапуска и удаление аккаунта. Для РФ отдельно загрузить бесплатный вариант без тупика покупки.

Передать в Play Console package name, трек, код версии и точный текст политики. Спросить о платёжном профиле и географии, не передавая банковские данные в форум.

## Материалы

[Проверки](Checklist.md) · [Excel](Checklist.xlsx) · [JSON](Requirements.json) · [Реестр](Sources.md)

[Регистрация и договор](Registration.md) · [Техническая приёмка](Technical_Requirements.md) · [Порядок подключения SDK](SDK_Integration.md) · [Идентификация игрока](Authentication.md) · [Сохранения и восстановление](Save_System.md) · [Пауза и возврат](Lifecycle.md) · [Рекламная интеграция](Advertising.md) · [Магазин и выдача](In_App_Purchases.md) · [События и метрики](Analytics.md) · [Документы и ограничения](Legal_Requirements.md) · [Карточка игры](Store_Listing.md) · [Прохождение модерации](Moderation.md) · [Риск возврата заявки](Common_Rejections.md) · [Проверка кандидата](Testing.md) · [Выпуск](Publishing.md) · [Обновление без потери данных](Updates.md) · [Разбор проблем](Troubleshooting.md) · [Куда обращаться](Contacts.md)

## Основания и дальнейшая проверка

[Gc0 — Get started with Play Console - Play Console Help](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en)

[Im0 — Control when app changes are reviewed and published - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA)

[Gx0 — Supported locations for developer and merchant registration - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9306917?rd=2)

[G0 — Suspension of seller services in Russia - Play Console Help](https://support.google.com/googleplay/android-developer/answer/15685001?hl=en-3)

[G1 — Changes to Google Play's billing system for users in Russia and Belarus - Play Console Help](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en)

[Gpk — Registering Play package names](https://support.google.com/googleplay/android-developer/answer/16984799?hl=en)

[Ga0 — Target API level requirements for Google Play apps - Play Console Help](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe)

[Gt0 — App testing requirements for new personal developer accounts - Play Console Help](https://support.google.com/googleplay/android-developer/answer/14151465)

[Gs0 — Add preview assets to showcase your app - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9866151?%3Bauthuser=115)

[Ul0 — Optimize your app’s size and stay within Google Play app size limits - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9859372?hl=en)

[Gn0 — Support 16 KB page sizes  |  Compatibility  |  Android Developers](https://developer.android.com/guide/practices/page-sizes)

[Bo0 — Use Play App Signing - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9842756)

[Gm0 — Regional Monetization Pause Policies - Publisher Policies Help](https://support.google.com/publisherpolicies/answer/15766875?hl=en)

[Gp0 — Payments - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en)

[Gf0 — Service fees - Play Console Help](https://support.google.com/googleplay/android-developer/answer/112622?hl=en&rd=1)

[Rb0 — Добавление приложения | Монетизация | Реклама в мобильных приложениях](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[Google Play Console](https://play.google.com/console/) · [Gc0](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
