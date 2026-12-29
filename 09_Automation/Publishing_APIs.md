# Границы автоматизации

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

| Цель | Подтверждённый путь или ограничение | Сверка |
| --- | --- | --- |
| Google Play | Android Publisher API, edits и tracks. Разделить тестовый трек, отправку на проверку и доступность пользователям. | [Bm0](https://developers.google.com/android-publisher/edits) · [Nr0](https://developers.google.com/android-publisher/tracks) · [Im0](https://support.google.com/googleplay/android-developer/answer/9859654?hl=en-CA) |
| Apple | App Store Connect API для review submissions. Сборку и обработку бинарного файла проверять отдельно от состояния заявки. | [Db0](https://developer.apple.com/documentation/appstoreconnectapi/review-submissions) · [Ni0](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases) · [Il0](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers) |
| RuStore | Изучить консольный API загрузки и статусов. Сверить полномочия на конкретный тип аккаунта, пакет и версию. | [JG0](https://www.rustore.ru/help/work-with-rustore-api/api-upload-publication-app) · [Dc0](https://www.rustore.ru/help/work-with-rustore-api/api-upload-publication-app/get-version-status) · [Zv0](https://developers.sber.ru/docs/ru/va/html/step-by-step/setup) |
| VK и ОК | VK Mini Apps Deploy относится к размещению веб-ресурсов. Право запуска игровой модерации через CLI не установлено. | [Ny0](https://github.com/VKCOM/vk-miniapps-deploy) · [Vi0](https://ok.ru/apiok/topic/157695278809208?st.layer.lg.fp=0&st.layer.lg.ftid=0) |
| Яндекс Игры | Готовить ZIP и автопроверки. Подача через Консоль. Проверенный универсальный публичный API отправки в этом срезе отсутствует. | [Bc0](https://yandex.ru/dev/games/doc/ru/concepts/quick-start.html) · [W0](https://yandex.ru/dev/games/doc/ru/concepts/moderation) |
| Telegram, MAX | Можно автоматизировать собственный хостинг. Bot API не удостоверяет допуск в каталог или оплату. | [T1](https://core.telegram.org/bots/api) · [Tm0](https://dev.max.ru/docs/webapps/introduction?_ccrz_cb=93b8e9ffeaa6&_rsc=1ib9p) |
| CrazyGames и Poki | Готовить артефакты, согласовывать отбор и подачу через портал и менеджера. | [Nu0](https://docs.crazygames.com/faq/) · [Po0](https://developers.poki.com/guide/revenue-deal-types) |
| Сайт | Контролировать размещение версии, доступность файлов и возврат указателя на предыдущий пакет. | Editor |

Поддержка официальной GitHub Action для каждой площадки не установлена. Не считать стороннюю автоматизацию кабинета разрешённым API. В этой работе внешние отправки не выполнялись.
