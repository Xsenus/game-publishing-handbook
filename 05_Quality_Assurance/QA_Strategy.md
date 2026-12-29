# Как устроена приёмка

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Соберите матрицу из типа устройства, клиента, локали, версии, сети, способа входа и наличия монетизации. Каждая заявленная площадка получает собственный прогон. Сначала пройдите критический путь во всех заявленных клиентах. Состояния отказа, поворот и переходы между клиентами проверяйте попарно. Покупки и восстановление прогоняйте полностью в каждой используемой витрине.

Изолированные правила проверяются в Vitest или Jest для веба, NUnit и Unity Test Framework для Unity, xUnit для .NET. Для Godot применяйте отдельную сцену или выбранный тестовый раннер. Playwright воспроизводит условия браузера. Эмулятор или облачная ферма расширяют покрытие, но не подтверждают поведение конкретной карты оплаты, аудиосессии, рекламного SDK и клиента соцсети. Проверку на устройстве завершайте журналом версии, шагов, факта и ожидаемого результата.

## Основания и дальнейшая проверка

[Zo0 — Emulation | Playwright](https://playwright.dev/docs/emulation)

[Is0 — ANRs  |  App quality  |  Android Developers](https://developer.android.com/topic/performance/vitals/anr?authuser=0&hl=en)

[Rt0 — Тестовые платежи в RuStore - инструкции и возможности](https://www.rustore.ru/help/developers/monetization/sandbox)

[Ki0 — Test your Google Play Billing Library integration  |  Android Developers](https://developer.android.com/google/play/billing/test?authuser=6)

[Zq0 — Testing subscriptions and In-App Purchases in TestFlight - Test a beta version - App Store Connect - Help - Apple Developer](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testing-subscriptions-and-in-app-purchases-in-testflight)
