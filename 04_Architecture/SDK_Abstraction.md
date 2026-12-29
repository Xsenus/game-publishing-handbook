# Контракты и ошибки

Версия 0.9.0 · Срез открытых материалов на 29.12.2026 · РФ и международный выпуск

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
