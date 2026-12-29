# Подписки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Предложение включает длительность, стоимость периода, продление, дату первого списания после пробного срока и способ отмены. Показывайте локальные цены из витрины. Подписка должна предоставлять ценность на протяжении оплаченного периода.

На сервере храните ссылку на цепочку подписки, ID конкретного периода, paid_until, состояние продления, дату отзыва и время последнего подтверждения. Отмена будущего продления сохраняет оплаченный доступ до конца срока при отсутствии отзыва. Grace period и приостановку обрабатывайте по состоянию провайдера, не добавляя вымышленных дней.

Прогоните покупку, продление, отмену, восстановление, смену устройства, задержку уведомления, истечение и возврат. При конфликте событий запросите текущее право. Устаревшее сообщение о продлении не должно возвращать отозванное право.

## Основания и дальнейшая проверка

[A0 — App Review Guidelines - Apple Developer](https://developer.apple.com/app-store/review/guidelines/)

[Ap0 — Transaction | Apple Developer Documentation](https://developer.apple.com/documentation/StoreKit/Transaction)

[Zq0 — Testing subscriptions and In-App Purchases in TestFlight - Test a beta version - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight)

[Gb0 — Integrate the Google Play Billing Library into your app  |  Android Developers](https://developer.android.com/google/play/billing/integrate)

[Gp0 — Payments - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en)

[Rt0 — Тестовые платежи в RuStore - инструкции и возможности](https://www.rustore.ru/help/developers/monetization/sandbox)

[Bg0 — Требования к приложениям в RuStore](https://www.rustore.ru/help/developers/publishing-and-verifying-apps/requirement-apps)
