# Конвейер поставки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Предложение для GitHub Actions. В PR запускайте восстановление зафиксированных зависимостей, проверку типов, тесты ядра, проверку переводов и тестовые адаптеры. После локальной приёмки соберите матрицу production с отдельной точкой входа и списком разрешённых зависимостей. Отдельно получите отчёт о размерах и запустите smoke с тем же артефактом. Приложите журнал, контрольную сумму и версию.

Храните ключи в защищённом окружении CI или сервисе подписи. Не открывайте их для сборок из непроверенных веток. Устанавливайте минимальные права для тестового трека. Загрузку на внутренний трек отделите от публикации. Перед внешней подачей сверяйте метаданные, юридические декларации и заявку с владельцем. Описание не запускает публикацию.

## Основания и дальнейшая проверка

[Bo0 — Use Play App Signing - Play Console Help](https://support.google.com/googleplay/android-developer/answer/9842756)

[Nr0 — APKs and Tracks  |  Google Play Developer API  |  Google for Developers](https://developers.google.com/android-publisher/tracks)

[Bm0 — Edits  |  Google Play Developer API  |  Google for Developers](https://developers.google.com/android-publisher/edits)

[Db0 — Review submissions | Apple Developer Documentation](https://developer.apple.com/documentation/appstoreconnectapi/review-submissions)

[JG0 — Загрузка и публикация приложений с помощью API RuStore](https://www.rustore.ru/help/work-with-rustore-api/api-upload-publication-app)
