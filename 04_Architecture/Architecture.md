# Архитектура одной игры для нескольких площадок

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

Для новой веб-головоломки рекомендую TypeScript + Phaser. Для карточных, idle, экономических и пошаговых игр отделите симуляцию от экранов. Для аркад и tower defense сравните Phaser с PixiJS на целевой нагрузке. Для существующих 2.5D и 3D проектов сохраните исправный движок, если реальный веб-экспорт проходит тест старта, управления и памяти. Для мобильного 3D первой проверкой выберите нативный экспорт. React полезен в меню и кабинетах. Перерисовку сцены оставьте вне жизненного цикла компонентов. Упаковка WebView не гарантирует самостоятельную ценность по правилам магазина.

## Адаптеры площадок

| Реализация команды | Цель | Ключевая зависимость |
| --- | --- | --- |
| YandexGamesAdapter | Яндекс Игры | ZIP, index.html в корне, после распаковки до 100 МБ. YaGames, Game Ready, язык из SDK. Гость с сохранением и добровольный вход. |
| RuStoreAdapter | RuStore | Подписанный APK либо AAB до 5 ГБ, для AAB каждый сформированный APK тоже до 5 ГБ. Подпись совместима с обновлением. Не предполагать наличие GMS. |
| VKGamesAdapter | VK Игры | Веб-сборка, VK Bridge, инициализация VKWebAppInit. Разделить ID по сети и игре. Проверить поддерживаемые методы на каждом клиенте. |
| OKGamesAdapter | ОК Игры | Новый маршрут — VK Bridge с vk_client=ok. Раздельные ключи хранения и пространства ID ОК. Существующая интеграция FAPI требует отдельного теста. |
| VKMiniAppsAdapter | VK Mini Apps | HTTPS, VK Bridge, обработка возврата и системных панелей. Доступ к storage и профилю обрабатывать независимо. |
| GooglePlayAdapter | Google Play | Подписанный AAB, Play App Signing, зарегистрированный пакет. Для новых игр и обновлений на телефонах target API ≥36. Сжатый базовый модуль ≤500 МБ, install-time суммарно ≤4 ГБ. Проверить 16 КБ для нативных библиотек. |
| AppStoreAdapter | Apple App Store | Подписанный архив из Xcode 26 или новее с SDK iOS 26, deployment target ≥13. Размер приложения после распаковки до 4 ГБ, отдельный предел исполняемого файла. Проверить офлайн и восстановление. |
| StandaloneWebAdapter | Сайт и PWA | Статическая сборка, при установке PWA добавить manifest и иконки. Обновлять кэш атомарно. Отдельно тестировать внешний iframe. |
| TelegramAdapter | Telegram Mini Apps | Telegram.WebApp, ready после загрузки UI. Проверять initData на сервере. Не считать initDataUnsafe доказательством личности. |
| MaxAdapter | MAX Mini Apps | MAX Bridge, WebApp.initData. Проверка подписанных параметров на сервере. Отдельная обработка закрытия и темы. |
| CrazyGamesAdapter | CrazyGames | Всего до 250 МБ и 1500 файлов. Начальная загрузка ≤50 МБ, для мобильной главной ≤20 МБ. Без SDK считается вся сборка. |
| PokiAdapter | Poki | Poki SDK, события старта и остановки, пауза на показе и возврат в игру. Протестировать браузерную версию в окружении площадки. |

В локальном контуре применяйте MockPlatformAdapter. Все имена в этой таблице проектные. Для сборки создавайте собственную точку входа со статическим импортом одного адаптера. Отсутствующую возможность адаптер сообщает явно. Отдельную витрину нельзя подменить результатом определения User-Agent.

## Контракты и ошибки

Ядро получает узкие интерфейсы через внедрение зависимостей. На запуске загрузите ядро, активируйте согласованные сервисы, запросите доступные возможности и запустите восстановление. Передайте AbortSignal. Для сетевых чтений ограничьте ожидание и повторы с увеличением интервала. При локальном тайм-ауте платежа сохраните pending до ответа провайдера. Повторная запись возможна с тем же ключом операции. Снимайте подписки при уничтожении сцены. Ниже интерфейсы вашего приложения.

~~~ts
export type Result<T> = {ok:true;value:T} | {ok:false;error:'offline'|'unsupported'|'cancelled'|'timeout'|'denied'|'pending'|'conflict'|'invalid'}
type Call<I,O> = (input:I, signal:AbortSignal)=>Promise<Result<O>>
type Player = {provider:string;subject:string;guest:boolean}
type Save = {owner:string;schema:number;revision:number;state:unknown}
type Product = {sku:string;storeId:string;displayPrice:string;kind:'consumable'|'permanent'|'subscription'}
type Receipt = {provider:string;transactionId:string;sku:string;status:'pending'|'granted'|'revoked'}
export interface IPlatformCapabilities {ads:boolean;payments:boolean;cloud:boolean;social:boolean}
export interface IPlatformLifecycle {ready():void; subscribe(onChange:(cause:string,paused:boolean)=>void):()=>void}
export interface IAuthenticationService {login:Call<void,Player>;logout:Call<void,void>}
export interface IPlayerService {current:Call<void,Player>}
export interface ISaveService {load:Call<string,Save|null>;save:Call<Save,number>}
export interface ICloudSaveService extends ISaveService {sync:Call<Save,Save>}
export interface IAdsService {show:Call<{placement:string;attempt:string},'closed'|'no_fill'|'reward_confirmed'>}
export interface IRewardService {claim:Call<{attempt:string;proof:string},'credited'|'already_credited'>}
export interface IPurchaseService {buy:Call<{sku:string;intentId:string},Receipt>;recover:Call<void,Receipt[]>}
export interface ISubscriptionService {refresh:Call<string,{active:boolean;until:string|null}>}
export interface IProductCatalog {list:Call<void,Product[]>}
export interface IAnalyticsService {record(event:string,fields:Record<string,string|number>):void}
export interface ILeaderboardService {submit:Call<{board:string;score:number},void>}
export interface IAchievementsService {unlock:Call<string,void>}
export interface ILocalizationService {locale():string;text(key:string):string}
export interface ISocialService {share:Call<string,void>}
export interface INotificationService {requestPermission:Call<void,boolean>}
export interface IConsentService {allowed(purpose:string):boolean}
export interface IAudioService {muteFor(cause:string,muted:boolean):void}
export interface IRemoteConfigService {flags:Call<void,Readonly<Record<string,boolean>>>}
export interface IErrorReportingService {report(component:string,code:string):void}
export interface IPlatformAdapter {
  init:Call<void,IPlatformCapabilities>
  lifecycle:IPlatformLifecycle;auth:IAuthenticationService;player:IPlayerService
  local:ISaveService;cloud:ICloudSaveService;ads:IAdsService;rewards:IRewardService
  purchases:IPurchaseService;subs:ISubscriptionService;catalog:IProductCatalog
  analytics:IAnalyticsService;leaders:ILeaderboardService;achievements:IAchievementsService
  locale:ILocalizationService;social:ISocialService;notify:INotificationService
  consent:IConsentService;audio:IAudioService;config:IRemoteConfigService;errors:IErrorReportingService
}
~~~

## Игровой цикл

Загрузка → проверка окружения → восстановление → интерактивный экран → игра. При появлении первой причины паузы сохранить состояние микшера, остановить ввод и такты. Источники — фон, потеря фокуса, системная панель, реклама, меню и платёж. Снятие одной причины не запускает игру при наличии остальных. После возврата сбросить delta time и синхронизировать серверный матч. При ошибке инициализации показать понятный повтор и доступный локальный режим там, где это разрешено.

## Хранилище

Ключ — игра, окружение, площадка, подтверждённый игрок. В документе хранить schema, revision, timestamp сервера и состояние. Сначала проверить новую копию, затем атомарно заменить указатель на последнюю успешную запись. При конфликте двух устройств сверить ревизии, сохранить обе копии и предложить выбор для несовместимого прогресса. Открытые уровни можно объединять по проверенным этапам. Баланс и платные права восстанавливаются только из журнала.

Для гостя явно показать риск удаления данных, если облако недоступно. При входе обеспечить подтверждённое связывание, не смешивать валюту двух профилей. Миграция должна повторяться без дублирования награды. Для отката предусмотреть совместимый формат или чтение старым клиентом.

## Реклама и звук

Контроллер принимает placement и состояние сцены. Решение = статическое право сборки ∩ включённый флаг ∩ возможность клиента ∩ допустимый возраст и согласия ∩ подходящий момент. Каждый запрос получает ID. Очередной запрос во время активного показа сразу отклоняется. Закрытие освобождает паузу, награда учитывается отдельно. При потере связи сверяйте незавершённые попытки с журналом. Вставляйте события через интерфейс адаптера, исключите зависимость игрового кода от названий callbacks провайдера.

## Заказы и восстановление

Внутренний SKU связывается с продуктом витрины по ключу приложения и окружения. intentId отличает попытку покупки, transactionId отличает подтверждённую операцию, уведомление имеет собственный ID. Сервер сверяет товар, количество, валюту и владельца с доверенным ответом провайдера. В одной транзакции создаёт проводку, право и запись на последующую отправку. Повторное завершение не выдаёт товар повторно. Для подписки отдельным событием является оплаченный период. Для расходуемого остатка нужна история движений.

На схемах показаны логические шаги. В некоторых SDK результат передаёт клиент, при наличии уведомления его принимает сервер. Финализация зависит от конкретного магазина.

### Успешная покупка

~~~mermaid
sequenceDiagram
    participant G as Игра
    participant S as Сервер
    participant P as Витрина
    participant D as Журнал
    G->>S: Создать намерение
    G->>P: Открыть оплату
    P-->>S: Событие или переданная квитанция
    S->>P: Проверить статус
    P-->>S: Оплачено
    S->>D: Записать выдачу и задачу завершения
    S->>P: Завершить по правилам витрины
    S-->>G: Обновить инвентарь
~~~

### Ошибка связи

~~~mermaid
sequenceDiagram
    participant G as Игра
    participant S as Сервер
    participant P as Витрина
    participant D as Журнал
    G->>P: Запустить покупку
    P--xG: Ответ потерян
    G->>S: Проверить ожидающий заказ
    S->>P: Запросить состояние
    S->>D: Оставить pending до ответа
    S-->>G: Ожидается сверка
~~~

### Отмена

~~~mermaid
sequenceDiagram
    participant G as Игра
    participant S as Сервер
    participant P as Витрина
    participant D as Журнал
    G->>P: Открыть окно
    P-->>G: Пользователь отменил
    G->>S: Передать результат
    S->>P: Проверить отсутствие списания
    S->>D: Закрыть намерение без выдачи
~~~

### Возврат

~~~mermaid
sequenceDiagram
    participant G as Игра
    participant S as Сервер
    participant P as Витрина
    participant D as Журнал
    P->>S: Уведомление об отзыве
    S->>P: Сверить текущее право
    S->>D: Уникальная компенсация исходной записи
    S-->>G: Применить обновлённые права
~~~

### Восстановление

~~~mermaid
sequenceDiagram
    participant G as Игра
    participant S as Сервер
    participant P as Витрина
    participant D as Журнал
    G->>S: Вход на новом устройстве
    S->>P: Сверить активные транзакции
    S->>D: Найти уже выданные и применить пропуски
    S-->>G: Вернуть итоговые права
~~~

## Сервер по мере необходимости

Для локальной игры без ценных товаров, собственного профиля и матчей достаточно одобренного хранилища площадки. Собственный сервер оправдан для покупок, межплатформенных прав, синхронизации устройств, общего прогресса и авторитетного матча. Рекомендуемая стартовая конфигурация — модульное приложение ASP.NET Core на .NET 10 LTS с актуальным обслуживанием, PostgreSQL, фоновой очередью outbox и Redis только для временного состояния.

REST обслуживает создание сессии, каталог, сверку заказа и сохранение с ожидаемой ревизией. SignalR нужен при одновременной игре. Вынесите авторитетный таймер и порядковый номер команды на сервер. После reconnect выдавайте snapshot и последующие события. Docker и Nginx изолируют веб-клиент, API и фоновые процессы. База хранит журнал, Redis не должен быть единственным подтверждением выдачи.

Секреты остаются на сервере. Метрики OpenTelemetry — задержка запуска, возраст ожидающей оплаты, число повторов, задержка outbox, ошибки сохранения и рассинхронизации. В логи передавать корреляцию, этап и код, исключить исходные данные авторизации, чеки и персональные данные. Периодически восстанавливайте резервную копию на отдельном стенде.

## Флаги и варианты сборки

Для каждого окружения храните тип площадки, app ID, соответствие SKU, ID рекламных мест, языки, перечень разрешённых модулей, требования к согласию и ограничения аудитории. В CI сравните итоговый набор файлов с разрешённым списком. При просрочке удалённых настроек безопасно отключайте необязательные функции. Удалённые флаги могут сузить проверенный набор возможностей. Нельзя добавлять незаявленную продажу поверх рассмотренной сборки.

~~~json
{
  "target": "YG",
  "environment": "review",
  "entry": "web-yg",
  "modules": [
    "platform-yg"
  ],
  "features": {
    "ads": true,
    "payments": false,
    "externalCheckout": false,
    "thirdPartyAnalytics": false
  },
  "languages": [
    "ru",
    "en"
  ],
  "testDoubles": false
}
~~~

## Границы репозитория

| Каталог | Содержание |
| --- | --- |
| packages/core | Правила, воспроизводимые команды, таймеры и модели без DOM |
| packages/contracts | Типы результата, интерфейсы, события и схемы сохранений |
| packages/platforms/<id> | Зависимости и мост одной площадки |
| apps/web-<id> | Точка входа, локализация, активы и разрешённый адаптер |
| apps/android и apps/ios | Варианты магазина, подпись и списки SDK |
| server | Профили, ledger, контент, события и сверка |
| tests | Макеты, сценарии повторов, парные миграции и визуальные эталоны |
| release | Отчёты о версиях и материалах без ключей и банковских данных |

## Контрольный эксперимент

Соберите одну одинаковую сцену с реальными текстурами, звуком и сохранением на двух кандидатах. Измерьте холодный и тёплый старт, размер загрузки, память после десяти повторов и задержку ввода на слабом телефоне. Сравните стоимость поддержки SDK, доступность лицензии и возможность автоматизации. Число прогонов — план эксперимента команды. Лицензионные цены движков в этой версии не сверены.

## Основания и дальнейшая проверка

[DN — Политика поддержки .NET](https://dotnet.microsoft.com/en-us/platform/support/policy)

[Iv0 — Phaser Docs | Phaser](https://phaser.io/oss/docs/)

[Iy0 — PixiJS | The HTML5 Creation Engine, now in 2D and 3D](https://pixijs.com/)

[Zn0 — Exporting for the Web — Godot Engine (4.x) documentation in English](https://docs.godotengine.org/cs/4.x/tutorials/export/exporting_for_web.html)

[Kr0 — Compare WebGPU and WebGL2 • Web graphics APIs • 6000.6 • Unity Editor](https://docs.unity.com/en-us/engine/6000.6/manual/platform-specific/webgl/develop/graphics/web-graphics-apis-intro)

[Ix0 — Publish to Web Platforms · Cocos Creator](https://docs.cocos.com/creator/3.4/en/editor/publish/publish-web.html)

[A0 — App Review Guidelines - Apple Developer](https://developer.apple.com/app-store/review/guidelines/)

[Yl0 — Методы SDK | Руководство разработчика](https://yandex.ru/dev/games/doc/ru/requirements/1/19)

[Vg0 — vk-bridge/packages/core/README.md at master · VKCOM/vk-bridge · GitHub](https://github.com/VKCOM/vk-bridge/blob/master/packages/core/README.md?plain=1)

[Dq0 — MAX Bridge — библиотека для мини-приложений | MAX для бизнеса](https://dev.max.ru/docs/webapps/bridge)

[Zg0 — Telegram Mini Apps](https://core.telegram.org/bots/webapps)

[Ze0 — SDK overview & events | Poki Documentation](https://developers.poki.com/guide/sdk-overview)

[C0 — Technical - CrazyGames Documentation](https://docs.crazygames.com/requirements/technical/)

[Gb0 — Integrate the Google Play Billing Library into your app  |  Android Developers](https://developer.android.com/google/play/billing/integrate)

[Ap0 — Transaction | Apple Developer Documentation](https://developer.apple.com/documentation/StoreKit/Transaction)

[Rp0 — Подтверждение покупки](https://www.rustore.ru/help/work-with-rustore-api/api-subscription-payment/confirm-purchase)
