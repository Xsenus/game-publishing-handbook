# Apple App Store · маршрут выпуска

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Полноценная iOS-игра при работающем членстве. После проверки банка. Главный риск — членство, банк и витрина.

| Решение | Что сделать |
| --- | --- |
| Вход | Apple Developer Program → individual либо organization → соглашения, налоги и банк → Bundle ID → App Store Connect → TestFlight → App Review с демонстрационным доступом → выбор выпуска. |
| Формат | Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление. |
| Реклама | Согласовать состав SDK и App Privacy. ATT перед отслеживанием. Для Kids Category крайне узкие исключения для сторонней рекламы и аналитики. |
| РСЯ | App Store поддержан сетью. Для детской версии исходно отключить. Проверить privacy manifests и поведение без разрешения ATT. |
| Магазин | Цифровые функции обычно через StoreKit IAP. Исключения для витрин и программ проверять по §3.1. Доступ к общим покупкам по условиям §3.1.3(b). |
| Россия | Оплата членства и получение средств на конкретный банк РФ не подтверждены. В РФ с 01.04.2026 покупки ограничены оставшимся балансом, проверить возможность погашения имеющихся кодов. |
| Выплаты и условия | $99 в год либо местная цена. Обычная комиссия 30%, для участников Small Business и соответствующих подписок 15%. При выполнении условий выплаты до 45 дней после фискального месяца. |
| Проверка | Ответ в App Store Connect. Указать путь к товару и тестовым функциям. При споре — App Review Board с доказательствами. |
| Материалы | От 1 до 10 снимков на требуемый размер, JPEG или PNG. Выбрать точный набор iPhone и iPad в таблице Apple для активных устройств. |

Оценка первого переноса — 64–160 ч, повторного — 24–56 ч. Это трудозатраты команды при готовом ядре, без ожидания договоров и ревью.

Создать Bundle ID, проверить entitlement и StoreKit в Sandbox. Запустить получение обновлений транзакций, восстановить права, завершить доставленную операцию.

В TestFlight пройти вход, отказ ATT, восстановление, отмену подписки и удаление аккаунта. Показать модератору уникальный игровой цикл.

Ответить в App Store Connect на конкретный пункт. При сохранении разногласий обратиться в App Review Board. Отдельно проверить доступ к банковской форме.

## Материалы

[Проверки](Checklist.md) · [Excel](Checklist.xlsx) · [JSON](Requirements.json) · [Реестр](Sources.md)

[Регистрация и договор](Registration.md) · [Техническая приёмка](Technical_Requirements.md) · [Порядок подключения SDK](SDK_Integration.md) · [Идентификация игрока](Authentication.md) · [Сохранения и восстановление](Save_System.md) · [Пауза и возврат](Lifecycle.md) · [Рекламная интеграция](Advertising.md) · [Магазин и выдача](In_App_Purchases.md) · [События и метрики](Analytics.md) · [Документы и ограничения](Legal_Requirements.md) · [Карточка игры](Store_Listing.md) · [Прохождение модерации](Moderation.md) · [Риск возврата заявки](Common_Rejections.md) · [Проверка кандидата](Testing.md) · [Выпуск](Publishing.md) · [Обновление без потери данных](Updates.md) · [Разбор проблем](Troubleshooting.md) · [Куда обращаться](Contacts.md)

## Основания и дальнейшая проверка

[Ae0 — Enrollment - Membership - Account - Help - Apple Developer](https://developer.apple.com/help/account/membership/program-enrollment)

[Zb0 — Membership Details - Apple Developer Program - Apple Developer](https://developer.apple.com/programs/whats-included/)

[Ab0 — About billing for Apple subscriptions and digital purchases in Russia – Apple Support (UK)](https://support.apple.com/en-gb/126891)

[As0 — SDK minimum requirements - Support - Apple Developer](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/)

[Amn — Upcoming Requirements — Apple](https://developer.apple.com/support/upcoming-requirements/)

[A0 — App Review Guidelines - Apple Developer](https://developer.apple.com/app-store/review/guidelines/)

[At0 — User Privacy and Data Use - Support - Apple Developer](https://developer.apple.com/support/user-privacy-and-data-use/)

[Ai0 — Screenshot specifications - App information - Reference - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)

[Ad0 — App Review - Distribute - Apple Developer](https://developer.apple.com/app-store/review/)

[Up0 — Overview of receiving payments - Getting paid - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments)

[Um0 — Maximum build file sizes - App uploads - Reference - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes/)

[Zq0 — Testing subscriptions and In-App Purchases in TestFlight - Test a beta version - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight)

[Ju1 — Appeal to the App Review Board - After submitting for review - App Review - Help - Apple Developer](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board)

[Rb0 — Добавление приложения | Монетизация | Реклама в мобильных приложениях](https://ads.yandex.com/helpcenter/ru/monetization/app/add)

## Точка входа

[App Store Connect](https://appstoreconnect.apple.com/) · [Ae0](https://developer.apple.com/help/account/membership/program-enrollment)

При недоступности формы откройте справку по ссылке рядом. Состояние вашей учётной записи требует отдельного входа.
