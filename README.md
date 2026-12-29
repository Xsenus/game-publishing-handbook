# Издание и монетизация игр

Рабочий справочник для подготовки браузерных и мобильных игр к модерации. Основная аудитория — разработчики из России, которые выпускают игры в РФ и за рубежом.

**База 0.9.0 · Проверка 29 декабря 2026 года · 12 основных каналов · 239 проверок**

> [!IMPORTANT]
> Перед подачей пройдите [дополнительные проверки двух аудитов](00_Research/Preflight_Addendum.md). Они пока не встроены в расчёт READY. Для обновления отдельно проверьте миграцию сохранений и покупок. При повторной публикации сверяйте требования с текущим договором и кабинетом.

## Быстрый доступ

| Задача | Материалы |
|---|---|
| Подготовить релиз | [Чек-лист на GitHub](06_Checklists/Master_Checklist.md) · [Excel](06_Checklists/Master_Checklist.xlsx) · [JSON](06_Checklists/Master_Checklist.json) |
| Запустить интерактивный справочник | [Скачать HTML](https://raw.githubusercontent.com/Xsenus/game-publishing-handbook/main/13_Dashboard/index.html) и открыть локально, либо скачать проект через **Code → Download ZIP** |
| Выбрать площадку | [Сравнение](01_Overview/Platforms_Overview.md) · [Доступность из РФ](01_Overview/Russia_Availability.md) · [Кабинеты разработчика](01_Overview/Developer_Consoles.md) |
| Подключить монетизацию | [РСЯ](03_Monetization/Yandex_RSY_Guide.md) · [Реклама](03_Monetization/Advertising_Compatibility.xlsx) · [Платежи](03_Monetization/Payment_Compatibility.xlsx) |
| Найти основания | [Реестр источников](00_Research/Sources_Register.json) · [Проверка и ограничения](00_Research/Audit_2026-12-29.md) · [Открытые вопросы](00_Research/Unverified_Information.md) |
| Дополнить справочник | [Порядок изменений](CONTRIBUTING.md) · [Регламент актуализации](00_Research/Update_Protocol.md) |

## По площадкам

[Яндекс Игры](02_Platforms/Yandex_Games/) · [ОК](02_Platforms/OK_Games/) · [VK Игры](02_Platforms/VK_Games/) · [VK Mini Apps](02_Platforms/VK_Mini_Apps/) · [RuStore](02_Platforms/RuStore/) · [Google Play](02_Platforms/Google_Play/) · [App Store](02_Platforms/Apple_App_Store/)

[Сайт и PWA](02_Platforms/Web/) · [Telegram](02_Platforms/Telegram/) · [MAX](02_Platforms/MAX/) · [CrazyGames](02_Platforms/CrazyGames/) · [Poki](02_Platforms/Poki/) · [Другие варианты](02_Platforms/Other_Platforms/)

Для ссылки на конкретную редакцию откройте нужный файл на GitHub и нажмите **Y**. Скопируйте адрес с идентификатором коммита. Рядом укажите ID проверки, например `YG-013`. Для ссылки на обновляемую редакцию используйте ветку `main`.

## Начните с одной сборки

1. Откройте [справочник](13_Dashboard/index.html) в обычном браузере. В «Профиле игры» укажите точную версию и одну площадку. Отметьте реальные функции, рынки и детскую аудиторию. Поля возраста и стран описательные, региональные флажки нужно поставить явно.
2. Сначала отфильтруйте P0 и NEEDS_REVIEW. Проверьте право публикации, договор, способ получения денег и заявленные SDK. Оставьте выключенными неподтверждённые инструменты. Отдельную копию заведите на каждую проверяемую поставку.
3. Сопоставьте список с [маршрутом площадки](01_Overview/Platforms_Overview.md). Пройдите проверку без кэша, без входа, с пропаданием сети и на предыдущем сохранении. Сохраните доказательства для каждого спорного пункта.
4. Экспортируйте проект в JSON перед перемещением HTML, очисткой браузера или переходом на другой компьютер. CSV содержит видимый список. Импорт добавляет проекты. База требований и формат экспорта проектов различны.
5. Для работы в Excel сделайте копию [мастер-файла](06_Checklists/Master_Checklist.xlsx). Выберите C5 на «Сводке». На листе «Проверки» заполните статус E, причину F и подтверждение G. Если функция отключена, примените NOT_APPLICABLE с причиной. В отличие от HTML в Excel условия функций обрабатываются вручную. Файлы не синхронизируются.

Проверяйте только условия своей сборки. P0 и P1 блокируют соответствующий этап. P2 и P3 — рекомендации. A — первичный источник, E — правило проекта, F — требуется подтверждение. Исключение обоснуйте. Статус F закрывайте ссылкой на применимый документ или номером ответа поддержки. Для доступа к полной записи ищите ID в главной базе. Общие шаги с ID ALL обязательны и в отдельных сборках с учётом условий применимости.

## Навигация

- [Решение и трудозатраты](01_Overview/Executive_Summary.md) · [Рейтинг](01_Overview/Platform_Ranking.xlsx) · [Россия](01_Overview/Russia_Availability.md)
- [РСЯ](03_Monetization/Yandex_RSY_Guide.md) · [Экономика](03_Monetization/Revenue_Model.xlsx) · [Сверка денег](03_Monetization/Payouts.md)
- [Архитектура](04_Architecture/Architecture.md) · [План тестов](05_Quality_Assurance/Test_Plan.md) · [Выпуск](09_Automation/Release_Process.md)
- [Документы](07_Legal/Required_Documents.md) · [Карточка](08_Marketing/Store_Listing.md) · [Примеры](10_Examples/README.md) · [План выпуска](11_Roadmaps/Publishing_Roadmap.md) · [Паспорт](12_Templates/Game_Passport.md)
- [Покрытие](00_Research/Research_Coverage.md) · [Пробелы](00_Research/Unverified_Information.md) · [Проверка комплекта](00_Research/Verification_Report.md) · [Обновление](00_Research/Update_Protocol.md)

Срез открытых материалов. Доступ к конкретному счёту, заключение соглашения и принятие отдельной игры проверяются непосредственно в кабинетах. Статус READY отражает заданные критерии команды. Браузерное хранилище локальное. Не включайте в журнал пароли, банковские данные, токены, чеки или данные игроков.

[Ссылки на кабинеты](01_Overview/Developer_Consoles.md) · [Публичные случаи отказов](05_Quality_Assurance/Moderation_Cases.md) · [Структура ZIP для Яндекса](09_Automation/verify_yg.py)
