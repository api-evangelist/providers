---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 155
  human_in_the_loop: 1
  name: Avito Agentic Access
  operation_count: 248
  slug: avito-agentic-access
  summary_line: 248 operations · 155 acting · 1 human-in-the-loop
api_count: 25
apis:
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: Для работы с API от своего лица необходимо получить токен авторизации — отдельный для каждой учетной записи на Авито. 1. Получаем **client_id** и **client_secret** в [личном кабинете](https://www.avit
  name: Avito Access API
  slug: avito-access-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Ads API from Avito — 23 operation(s) for ads.
  name: Avito Ads API
  slug: avito-ads-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: Для работы с API приложений от лица пользователя есть возможность получить токен через Authorization Code механизм протокола OAuth2. Для этого в первую очередь нужно зарегистрировать приложение на htt
  name: Avito ApplicationAccess API
  slug: avito-applicationaccess-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Auction API from Avito — 1 operation(s) for auction.
  name: Avito Auction API
  slug: avito-auction-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The Authorization API from Avito — 1 operation(s) for authorization.
  name: Avito Authorization API
  slug: avito-authorization-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: Методы API для получения информации об автозагрузке объявлений
  name: Avito Autoload API
  slug: avito-autoload-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для работы с автостратегией в категории
  name: Avito Autostrategy API
  slug: avito-autostrategy-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: 'С помощью API данного раздела вы можете получить информацию о балансе средств агентства и всех операций с ним. ### Типы авторизации Для использования данного API запрос должен быть авторизован. API Ав'
  name: Avito Balance API
  slug: avito-balance-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Call API from Avito — 4 operation(s) for call.
  name: Avito Call API
  slug: avito-call-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Calltracking API from Avito — 3 operation(s) for calltracking.
  name: Avito Calltracking API
  slug: avito-calltracking-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Chat API from Avito — 4 operation(s) for chat.
  name: Avito Chat API
  slug: avito-chat-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The CheckAhUserV1 API from Avito — 1 operation(s) for checkahuserv1.
  name: Avito CheckAhUserV1 API
  slug: avito-checkahuserv1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The CheckAhUserV2 API from Avito — 1 operation(s) for checkahuserv2.
  name: Avito CheckAhUserV2 API
  slug: avito-checkahuserv2-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Core API from Avito — 1 operation(s) for core.
  name: Avito Core API
  slug: avito-core-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: '# Методы для работы с сервисом CPA Описание API произведено в формате [**Swagger 3.0**](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.0.md). Вы можете использовать данный файл '
  name: Avito Cpa API
  slug: avito-cpa-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Cpxpromo API from Avito — 5 operation(s) for cpxpromo.
  name: Avito Cpxpromo API
  slug: avito-cpxpromo-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The DeliverySandbox API from Avito — 9 operation(s) for deliverysandbox.
  name: Avito DeliverySandbox API
  slug: avito-deliverysandbox-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The DeliveryTariffication API from Avito — 3 operation(s) for deliverytariffication.
  name: Avito DeliveryTariffication API
  slug: avito-deliverytariffication-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The Evaluation API from Avito — 5 operation(s) for evaluation.
  name: Avito Evaluation API
  slug: avito-evaluation-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The GetAhInfoV1 API from Avito — 1 operation(s) for getahinfov1.
  name: Avito GetAhInfoV1 API
  slug: avito-getahinfov1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The GetEmployeesV1 API from Avito — 1 operation(s) for getemployeesv1.
  name: Avito GetEmployeesV1 API
  slug: avito-getemployeesv1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: С помощью API данного раздела вы можете приглашать в агентство новых клиентов. [Отправьте](#operation/agencyUsersInviteSend) приглашение новому клиенту и получите идентификатор приглашения. Затем по и
  name: Avito Invite API
  slug: avito-invite-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: Общие методы API для работы с объявлениями на Авито Описание API произведено в формате [**Swagger 3.0**](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.0.md). Вы можете использо
  name: Avito Item API
  slug: avito-item-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для размещения, редактирования и снятия с публикации вакансии Авито Работа Описание API произведено в формате [**Swagger 3.0**](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.
  name: Avito Job API
  slug: avito-job-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The LinkItemsV1 API from Avito — 1 operation(s) for linkitemsv1.
  name: Avito LinkItemsV1 API
  slug: avito-linkitemsv1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The ListCompanyPhonesV1 API from Avito — 1 operation(s) for listcompanyphonesv1.
  name: Avito ListCompanyPhonesV1 API
  slug: avito-listcompanyphonesv1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The ListItemsByEmployeeIdV1 API from Avito — 1 operation(s) for listitemsbyemployeeidv1.
  name: Avito ListItemsByEmployeeIdV1 API
  slug: avito-listitemsbyemployeeidv1-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для интеграции между мессенджером Авито и сторонней системой в обе стороны.
  name: Avito Messenger API
  slug: avito-messenger-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The OfflineMonitoring API from Avito — 4 operation(s) for offlinemonitoring.
  name: Avito OfflineMonitoring API
  slug: avito-offlinemonitoring-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Order Management API from Avito — 12 operation(s) for order management.
  name: Avito Order Management API
  slug: avito-order-management-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The ParcelProcessing API from Avito — 9 operation(s) for parcelprocessing.
  name: Avito ParcelProcessing API
  slug: avito-parcelprocessing-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: 'С помощью API данного раздела вы можете получать актуальную информацию о клиентах агентства. ### Типы авторизации Для использования данного API запрос должен быть авторизован. API Авито Promo использу'
  name: Avito Profile API
  slug: avito-profile-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: Общее API для чтения информации об услугах продвижения.
  name: Avito Promotion API
  slug: avito-promotion-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для управления услугой "Продвижение с прогнозом".
  name: Avito Promotion_BBIP API
  slug: avito-promotion-bbip-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для работы с рейтингами и отзывами
  name: Avito Ratings API
  slug: avito-ratings-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Realty API from Avito — 7 operation(s) for realty.
  name: Avito Realty API
  slug: avito-realty-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The Report API from Avito — 10 operation(s) for report.
  name: Avito Report API
  slug: avito-report-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The RisksAssessment API from Avito — 2 operation(s) for risksassessment.
  name: Avito RisksAssessment API
  slug: avito-risksassessment-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The Signal API from Avito — 1 operation(s) for signal.
  name: Avito Signal API
  slug: avito-signal-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The SpecialOffers API from Avito — 5 operation(s) for specialoffers.
  name: Avito SpecialOffers API
  slug: avito-specialoffers-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: 'С помощью API данного раздела вы можете получать статистику по объявлениям и расходам клиентов. ### Типы авторизации Для использования данного API запрос должен быть авторизован. API Авито Promo испол'
  name: Avito Statistics API
  slug: avito-statistics-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Stock Management API from Avito — 2 operation(s) for stock management.
  name: Avito Stock Management API
  slug: avito-stock-management-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: С помощью API данного раздела вы можете узнать статус клиентов, проверив их ИНН. За клиентов в статусе «Новый» или «Аплифт» агентству выплачивается комиссия. Подробные правила указаны в соглашении о п
  name: Avito Targeting API
  slug: avito-targeting-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: API для работы с Тарифами
  name: Avito Tariff API
  slug: avito-tariff-api
- baseURL: https://pro.autoteka.ru
  baseurl_source: contract
  description: The Teaser API from Avito — 2 operation(s) for teaser.
  name: Avito Teaser API
  slug: avito-teaser-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The TerminalManagement API from Avito — 3 operation(s) for terminalmanagement.
  name: Avito TerminalManagement API
  slug: avito-terminalmanagement-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: С помощью API данного раздела вы можете выполнять переводы средств клиентам и отслеживать транзакции. [Выполните](#operation/agencyBalance) перевод средств на счёт клиента и получите идентификатор тра
  name: Avito Transactions API
  slug: avito-transactions-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The Trx Promo API from Avito — 3 operation(s) for trx promo.
  name: Avito Trx Promo API
  slug: avito-trx-promo-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: '# API для получения баланса кошелька пользователя, истории операций и инфорации об авторизованном пользователе Описание API произведено в формате [**Swagger 3.0**](https://github.com/OAI/OpenAPI-Speci'
  name: Avito User API
  slug: avito-user-api
- baseURL: https://api.avito.ru/
  baseurl_source: declared
  description: The XDelivery API from Avito — 7 operation(s) for xdelivery.
  name: Avito XDelivery API
  slug: avito-xdelivery-api
- baseURL: https://pro.autoteka.ru/
  baseurl_source: declared
  description: The Reference Data API from Avito, for reference data.
  name: Avito Reference Data API
  slug: avito-reference-data-api
artifact_total: 285
asyncapis:
- description: ''
  name: Avito Webhooks
  slug: avito-webhooks
collections:
- collection_type: open
  name: Иерархия Аккаунтов Access API
  slug: open-avito-access-api
- collection_type: open
  name: Иерархия Аккаунтов Access Ads API
  slug: open-avito-ads-api
- collection_type: open
  name: Иерархия Аккаунтов Access ApplicationAccess API
  slug: open-avito-applicationaccess-api
- collection_type: open
  name: Иерархия Аккаунтов Access Auction API
  slug: open-avito-auction-api
- collection_type: open
  name: Иерархия Аккаунтов Access Authorization API
  slug: open-avito-authorization-api
- collection_type: open
  name: Иерархия Аккаунтов Access Autoload API
  slug: open-avito-autoload-api
- collection_type: open
  name: Иерархия Аккаунтов Access Autostrategy API
  slug: open-avito-autostrategy-api
- collection_type: open
  name: Иерархия Аккаунтов Access balance API
  slug: open-avito-balance-api
- collection_type: open
  name: Иерархия Аккаунтов Access Call API
  slug: open-avito-call-api
- collection_type: open
  name: Иерархия Аккаунтов Access Calltracking API
  slug: open-avito-calltracking-api
- collection_type: open
  name: Иерархия Аккаунтов Access Chat API
  slug: open-avito-chat-api
- collection_type: open
  name: Иерархия Аккаунтов Access CheckAhUserV1 API
  slug: open-avito-checkahuserv1-api
- collection_type: open
  name: Иерархия Аккаунтов Access CheckAhUserV2 API
  slug: open-avito-checkahuserv2-api
- collection_type: open
  name: Иерархия Аккаунтов Access Core API
  slug: open-avito-core-api
- collection_type: open
  name: Иерархия Аккаунтов Access Cpa API
  slug: open-avito-cpa-api
- collection_type: open
  name: Иерархия Аккаунтов Access Cpxpromo API
  slug: open-avito-cpxpromo-api
- collection_type: open
  name: Иерархия Аккаунтов Access DeliverySandbox API
  slug: open-avito-deliverysandbox-api
- collection_type: open
  name: Иерархия Аккаунтов Access DeliveryTariffication API
  slug: open-avito-deliverytariffication-api
- collection_type: open
  name: Иерархия Аккаунтов Access Evaluation API
  slug: open-avito-evaluation-api
- collection_type: open
  name: Иерархия Аккаунтов Access GetAhInfoV1 API
  slug: open-avito-getahinfov1-api
- collection_type: open
  name: Иерархия Аккаунтов Access GetEmployeesV1 API
  slug: open-avito-getemployeesv1-api
- collection_type: open
  name: Иерархия Аккаунтов Access invite API
  slug: open-avito-invite-api
- collection_type: open
  name: Иерархия Аккаунтов Access Item API
  slug: open-avito-item-api
- collection_type: open
  name: Иерархия Аккаунтов Access Job API
  slug: open-avito-job-api
- collection_type: open
  name: Иерархия Аккаунтов Access LinkItemsV1 API
  slug: open-avito-linkitemsv1-api
- collection_type: open
  name: Иерархия Аккаунтов Access ListCompanyPhonesV1 API
  slug: open-avito-listcompanyphonesv1-api
- collection_type: open
  name: Иерархия Аккаунтов Access ListItemsByEmployeeIdV1 API
  slug: open-avito-listitemsbyemployeeidv1-api
- collection_type: open
  name: Иерархия Аккаунтов Access Messenger API
  slug: open-avito-messenger-api
- collection_type: open
  name: Иерархия Аккаунтов Access OfflineMonitoring API
  slug: open-avito-offlinemonitoring-api
- collection_type: open
  name: Иерархия Аккаунтов Access Order Management API
  slug: open-avito-order-management-api
- collection_type: open
  name: Иерархия Аккаунтов Access ParcelProcessing API
  slug: open-avito-parcelprocessing-api
- collection_type: open
  name: Иерархия Аккаунтов Access profile API
  slug: open-avito-profile-api
- collection_type: open
  name: Иерархия Аккаунтов Access Promotion API
  slug: open-avito-promotion-api
- collection_type: open
  name: Иерархия Аккаунтов Access Promotion_BBIP API
  slug: open-avito-promotion-bbip-api
- collection_type: open
  name: Иерархия Аккаунтов Access Ratings API
  slug: open-avito-ratings-api
- collection_type: open
  name: Иерархия Аккаунтов Access Realty API
  slug: open-avito-realty-api
- collection_type: open
  name: Иерархия Аккаунтов Access ReferenceData API
  slug: open-avito-referencedata-api
- collection_type: open
  name: Иерархия Аккаунтов Access Report API
  slug: open-avito-report-api
- collection_type: open
  name: Иерархия Аккаунтов Access RisksAssessment API
  slug: open-avito-risksassessment-api
- collection_type: open
  name: Иерархия Аккаунтов Access Signal API
  slug: open-avito-signal-api
- collection_type: open
  name: Иерархия Аккаунтов Access SpecialOffers API
  slug: open-avito-specialoffers-api
- collection_type: open
  name: Иерархия Аккаунтов Access statistics API
  slug: open-avito-statistics-api
- collection_type: open
  name: Иерархия Аккаунтов Access Stock Management API
  slug: open-avito-stock-management-api
- collection_type: open
  name: Иерархия Аккаунтов Access targeting API
  slug: open-avito-targeting-api
- collection_type: open
  name: Иерархия Аккаунтов Access Tariff API
  slug: open-avito-tariff-api
- collection_type: open
  name: Иерархия Аккаунтов Access Teaser API
  slug: open-avito-teaser-api
- collection_type: open
  name: Иерархия Аккаунтов Access TerminalManagement API
  slug: open-avito-terminalmanagement-api
- collection_type: open
  name: Иерархия Аккаунтов Access transactions API
  slug: open-avito-transactions-api
- collection_type: open
  name: Иерархия Аккаунтов Access Trx Promo API
  slug: open-avito-trx-promo-api
- collection_type: open
  name: Иерархия Аккаунтов Access User API
  slug: open-avito-user-api
- collection_type: open
  name: Иерархия Аккаунтов Access XDelivery API
  slug: open-avito-xdelivery-api
common:
- group: agent
  href: https://artifacts.apis.io/avito/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/avito/rules/avito-rules.yml
  title: ''
  type: Spectral
  url: rules/avito-rules.yml
- group: design
  href: https://artifacts.apis.io/avito/json-ld/avito-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avito-context.jsonld
- group: design
  href: https://artifacts.apis.io/avito/vocabulary/avito-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avito-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/avito/asyncapi/avito-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/avito-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/avito/lifecycle/avito-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/avito-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/avito/hosts/avito-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avito-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.avito.ru/blog/
- group: other
  href: https://artifacts.apis.io/avito/capabilities/avito-capability-edges.yml
  title: Avito Business Capability Map
  type: CapabilityMap
  url: capabilities/avito-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/avito/security/avito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avito-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/avito/agentic-access/avito-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avito-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/avito/scopes/avito-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avito-scopes.yml
- group: auth
  href: https://artifacts.apis.io/avito/authentication/avito-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avito-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.avito.ru
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.avito.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.avito.ru/api-catalog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.avito.ru/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.avito.ru/about-api
- group: auth
  title: ''
  type: Authorization
  url: https://developers.avito.ru/api-catalog/auth/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.avito.ru/api-updates
- group: operate
  title: ''
  type: Support
  url: https://support.avito.ru/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avito.ru/legal/pro_tools/public-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avito.ru/safety/personal/company
- group: start
  title: ''
  type: SignUp
  url: https://developers.avito.ru/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avito-tech
- group: other
  title: ''
  type: Business
  url: https://www.avito.ru/business
- group: operate
  href: https://artifacts.apis.io/avito/rate-limits/avito-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avito-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/avito/errors/avito-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avito-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avito/conventions/avito-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avito-conventions.yml
- group: design
  href: https://artifacts.apis.io/avito/lifecycle/avito-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avito-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avito/conformance/avito-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avito-conformance.yml
- group: design
  href: https://artifacts.apis.io/avito/data-model/avito-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avito-data-model.yml
- group: agent
  href: https://artifacts.apis.io/avito/mcp/avito-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/avito-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avito/well-known/avito-well-known.yml
  title: Publish listings via Avito Autoload feed
  type: WellKnown
  url: well-known/avito-well-known.yml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-accounts-hierarchy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-accounts-hierarchy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-ads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-ads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-auction-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-auction-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-autoload-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-autoload-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-autostrategy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-autostrategy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-autoteka-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-autoteka-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-calltracking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-calltracking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-cpa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-cpa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-cpxpromo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-cpxpromo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-delivery-sandbox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-delivery-sandbox-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-item-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-item-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-job-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-job-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-messenger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-messenger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-order-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-order-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-promo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-promo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-promotion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-promotion-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-ratings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-ratings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-realty-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-realty-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-sbc-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-sbc-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-stock-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-stock-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-str-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-str-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-tariff-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-tariff-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-trxpromo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-trxpromo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avito/overlays/avito-user-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avito-user-overlay.yaml
- group: design
  href: https://artifacts.apis.io/avito/openapi/_original/avito-messenger-openapi.json
  title: ''
  type: Webhooks
  url: openapi/_original/avito-messenger-openapi.json
coverage:
  checked: '2026-12-12'
  detail: Developer portal pages return IP-restricted HTML and block access to OpenAPI files.
  evidence:
  - status: 200
    url: https://developers.avito.ru/about-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Avito is Russia's largest online classifieds platform (avito.ru), founded in 2007, where individuals and businesses buy and sell across goods, vehicles, real estate, jobs and services. For business sellers and integrators Avito publishes a public Developer Portal (developers.avito.ru) exposing 25 OpenAPI 3.0.0 REST APIs on api.avito.ru covering item/listing management, autoload feed ingestion, the buyer-seller messenger, delivery, order and stock management, ratings and reviews, advertising and CPA/promotion campaigns, short-term rental, jobs (Avito.Rabota), and Autoteka vehicle history. All APIs use OAuth 2.0 (authorization_code for acting on behalf of users, client_credentials for a business's own account) with scoped access and per-minute rate limiting.
image: https://m.avito.ru/icons/open-graph-default.svg
json_schemas:
- name: AddAreasRequest
  property_count: 0
  slug: avito-add-areas-request
- name: addBlacklistRequestBody
  property_count: 1
  slug: avito-add-blacklist-request-body
- name: AddTariffReply
  property_count: 2
  slug: avito-add-tariff-reply
- name: AddTariffRequestV2
  property_count: 6
  slug: avito-add-tariff-request-v2
- name: AddTaskReply
  property_count: 2
  slug: avito-add-task-reply
- name: AddTerminalsReply
  property_count: 2
  slug: avito-add-terminals-reply
- name: AddTerminalsRequest
  property_count: 0
  slug: avito-add-terminals-request
- name: amountKopecks
  property_count: 0
  slug: avito-amount-kopecks
- name: AnalyticsRequest
  property_count: 8
  slug: avito-analytics-request
- name: AnnouncementsCreateRequest3PL
  property_count: 7
  slug: avito-announcements-create-request3-pl
- name: requestBody
  property_count: 1
  slug: avito-apply-req
- name: okResponse
  property_count: 1
  slug: avito-apply-response
- name: AutoBid
  property_count: 4
  slug: avito-auto-bid
- name: Balance
  property_count: 2
  slug: avito-balance
- name: BaseParams
  property_count: 8
  slug: avito-base-params
- name: Budget
  property_count: 4
  slug: avito-budget
- name: CallById
  property_count: 1
  slug: avito-call-by-id
- name: CallV2
  property_count: 14
  slug: avito-call-v2
- name: CallsByTime
  property_count: 3
  slug: avito-calls-by-time
- name: Campaign
  property_count: 14
  slug: avito-campaign
- name: okResponse
  property_count: 1
  slug: avito-cancel-response
- name: ChangeParcelRequest
  property_count: 4
  slug: avito-change-parcel-request
- name: ChangeParcelResultRequest
  property_count: 4
  slug: avito-change-parcel-result-request
- name: ChangeParcelsRequest
  property_count: 2
  slug: avito-change-parcels-request
- name: Chat
  property_count: 6
  slug: avito-chat
- name: okResponse
  property_count: 1
  slug: avito-commission-response
- name: CompanyPhonesResult
  property_count: 1
  slug: avito-company-phones-result
- name: CpaError
  property_count: 2
  slug: avito-cpa-error
- name: CreateAnswerRequestBody
  property_count: 2
  slug: avito-create-answer-request-body
- name: CreateAnswerResponse
  property_count: 2
  slug: avito-create-answer-response
- name: CreateCampaignRequestBody
  property_count: 10
  slug: avito-create-campaign-request-body
- name: CreateComplaint
  property_count: 2
  slug: avito-create-complaint
- name: CreateComplaintV4In
  property_count: 2
  slug: avito-create-complaint-v4-in
- name: CreateParcelRequest
  property_count: 10
  slug: avito-create-parcel-request
- name: CreateSandboxParcelV2
  property_count: 5
  slug: avito-create-sandbox-parcel-v2
- name: CreateScoringResponseBodyAutoteka
  property_count: 1
  slug: avito-create-scoring-response-body-autoteka
- name: CreateTeaserResponseBodyAutoteka
  property_count: 1
  slug: avito-create-teaser-response-body-autoteka
- name: customAreaScheduleRequest
  property_count: 0
  slug: avito-custom-area-schedule-request
- name: dateTime
  property_count: 0
  slug: avito-date-time
- name: DeliverySetOrderPropertiesReply
  property_count: 2
  slug: avito-delivery-set-order-properties-reply
- name: DeliverySetRealAddressRequest
  property_count: 2
  slug: avito-delivery-set-real-address-request
- name: DeliveryTrackingRequest
  property_count: 8
  slug: avito-delivery-tracking-request
- name: EditCampaignRequestBody
  property_count: 9
  slug: avito-edit-campaign-request-body
- name: errorMessage
  property_count: 0
  slug: avito-error-message
- name: Error
  property_count: 3
  slug: avito-error
- name: GetActivePackageResponseBodyAutoteka
  property_count: 1
  slug: avito-get-active-package-response-body-autoteka
- name: GetApplicationsByIdsResult
  property_count: 1
  slug: avito-get-applications-by-ids-result
- name: GetBbipForecastByItemsV1Req
  property_count: 1
  slug: avito-get-bbip-forecast-by-items-v1-req
- name: GetBbipForecastByItemsV1Resp
  property_count: 3
  slug: avito-get-bbip-forecast-by-items-v1-resp
- name: GetBbipSuggestsV1Req
  property_count: 1
  slug: avito-get-bbip-suggests-v1-req
- name: GetBbipSuggestsV1Resp
  property_count: 2
  slug: avito-get-bbip-suggests-v1-resp
- name: getBidsOut
  property_count: 4
  slug: avito-get-bids-out
- name: GetBudgetRequestBody
  property_count: 4
  slug: avito-get-budget-request-body
- name: GetCampaignsRequestBody
  property_count: 5
  slug: avito-get-campaigns-request-body
- name: getDeliveryCourierConfirmationResponse
  property_count: 2
  slug: avito-get-delivery-courier-confirmation-response
- name: GetEmployeesResult
  property_count: 0
  slug: avito-get-employees-result
- name: GetOrderStatusV1Req
  property_count: 1
  slug: avito-get-order-status-v1-req
- name: GetOrderStatusV1Resp
  property_count: 5
  slug: avito-get-order-status-v1-resp
- name: getPromotionsByItemIdsIn
  property_count: 1
  slug: avito-get-promotions-by-item-ids-in
- name: getPromotionsByItemIdsOut
  property_count: 1
  slug: avito-get-promotions-by-item-ids-out
- name: GetRatingInfoResponse
  property_count: 2
  slug: avito-get-rating-info-response
- name: GetReportsListResponseDataAutoteka
  property_count: 1
  slug: avito-get-reports-list-response-data-autoteka
- name: GetReviewsResponse
  property_count: 2
  slug: avito-get-reviews-response
- name: GetScoring
  property_count: 1
  slug: avito-get-scoring
- name: GetServicesByItemsV1Req
  property_count: 1
  slug: avito-get-services-by-items-v1-req
- name: GetServicesByItemsV1Resp
  property_count: 2
  slug: avito-get-services-by-items-v1-resp
- name: GetTaskReply
  property_count: 2
  slug: avito-get-task-reply
- name: GetTokenOAuthRequest
  property_count: 4
  slug: avito-get-token-oauth-request
- name: GetTokenRequest
  property_count: 3
  slug: avito-get-token-request
- name: id
  property_count: 0
  slug: avito-id
- name: ids
  property_count: 0
  slug: avito-ids
- name: inn
  property_count: 0
  slug: avito-inn
- name: inviteId
  property_count: 1
  slug: avito-invite-id
- name: ItemInfoAutoloadV2
  property_count: 9
  slug: avito-item-info-autoload-v2
- name: ItemInfoAvito
  property_count: 6
  slug: avito-item-info-avito
- name: ItemInfoReportAutoloadV2
  property_count: 9
  slug: avito-item-info-report-autoload-v2
- name: ItemsInfoWithCategoryAvito
  property_count: 2
  slug: avito-items-info-with-category-avito
- name: limit
  property_count: 0
  slug: avito-limit
- name: LinkItems
  property_count: 2
  slug: avito-link-items
- name: linkType
  property_count: 0
  slug: avito-link-type
- name: ListItemsByEmployeeIdBody
  property_count: 3
  slug: avito-list-items-by-employee-id-body
- name: ListItemsByEmployeeIdResult
  property_count: 2
  slug: avito-list-items-by-employee-id-result
- name: ListOrdersByUserV1Req
  property_count: 1
  slug: avito-list-orders-by-user-v1-req
- name: ListOrdersByUserV1Resp
  property_count: 2
  slug: avito-list-orders-by-user-v1-resp
- name: ManualBid
  property_count: 4
  slug: avito-manual-bid
- name: Messages
  property_count: 0
  slug: avito-messages
- name: offset
  property_count: 0
  slug: avito-offset
- name: okResponseStatus
  property_count: 0
  slug: avito-ok-response-status
- name: openApiAvailableResponseBody
  property_count: 1
  slug: avito-open-api-available-response-body
- name: OpenApiChatsComposition
  property_count: 4
  slug: avito-open-api-chats-composition
- name: openApiMultiConfirmRequestBody
  property_count: 2
  slug: avito-open-api-multi-confirm-request-body
- name: openApiMultiCreateResponseBody
  property_count: 2
  slug: avito-open-api-multi-create-response-body
- name: openApiStatsRequestBody
  property_count: 2
  slug: avito-open-api-stats-request-body
- name: openApiStatsResponseBody
  property_count: 1
  slug: avito-open-api-stats-response-body
- name: openApiTariffInfoResponseBody
  property_count: 1
  slug: avito-open-api-tariff-info-response-body
- name: OpenAPIChatsByTimeIn
  property_count: 3
  slug: avito-open-apichats-by-time-in
- name: OpenAPIChatsByTimeV2In
  property_count: 3
  slug: avito-open-apichats-by-time-v2-in
- name: OpenAPIPhonesInfoFromChatsIn
  property_count: 3
  slug: avito-open-apiphones-info-from-chats-in
- name: OpenAPIPhonesInfoFromChatsOut
  property_count: 6
  slug: avito-open-apiphones-info-from-chats-out
- name: orderAcceptReturnOrderRequest
  property_count: 3
  slug: avito-order-accept-return-order-request
- name: orderApplyTransitionRequest
  property_count: 3
  slug: avito-order-apply-transition-request
- name: OrderBbipForItemsV1Req
  property_count: 1
  slug: avito-order-bbip-for-items-v1-req
- name: OrderBbipForItemsV1Resp
  property_count: 2
  slug: avito-order-bbip-for-items-v1-resp
- name: orderCNCSetDetailsRequest
  property_count: 5
  slug: avito-order-cncset-details-request
- name: orderSetTrackingNumberResponse
  property_count: 2
  slug: avito-order-set-tracking-number-response
- name: packageIdRequestBodyV2
  property_count: 1
  slug: avito-package-id-request-body-v2
- name: ParamPricesRealty
  property_count: 1
  slug: avito-param-prices-realty
- name: PostCalendarData
  property_count: 2
  slug: avito-post-calendar-data
- name: PostCalendarDataV2
  property_count: 3
  slug: avito-post-calendar-data-v2
- name: RealtyBooking
  property_count: 9
  slug: avito-realty-booking
- name: RefreshRequest
  property_count: 4
  slug: avito-refresh-request
- name: RemoveAnswerResponse
  property_count: 1
  slug: avito-remove-answer-response
- name: RemovePromotion
  property_count: 1
  slug: avito-remove-promotion
- name: ReportAutoloadV2
  property_count: 9
  slug: avito-report-autoload-v2
- name: ReportAutoloadV3
  property_count: 9
  slug: avito-report-autoload-v3
- name: RequestByRegNumberAutoteka
  property_count: 1
  slug: avito-request-by-reg-number-autoteka
- name: RequestByVinAutoteka
  property_count: 1
  slug: avito-request-by-vin-autoteka
- name: RequestCatalogsResolve
  property_count: 1
  slug: avito-request-catalogs-resolve
- name: RequestGetLeads
  property_count: 3
  slug: avito-request-get-leads
- name: RequestMonitoringAddVinBucket
  property_count: 1
  slug: avito-request-monitoring-add-vin-bucket
- name: RequestMonitoringRemoveVinBucket
  property_count: 1
  slug: avito-request-monitoring-remove-vin-bucket
- name: RequestOperationsHistory
  property_count: 2
  slug: avito-request-operations-history
- name: RequestPreviewByItemIdAutoteka
  property_count: 1
  slug: avito-request-preview-by-item-id-autoteka
- name: RequestPreviewResponseBodyAutoteka
  property_count: 1
  slug: avito-request-preview-response-body-autoteka
- name: RequestReportByPreviewIdAutoteka
  property_count: 1
  slug: avito-request-report-by-preview-id-autoteka
- name: RequestReportByVehicleIdAutoteka
  property_count: 1
  slug: avito-request-report-by-vehicle-id-autoteka
- name: RequestTeaserByVehicleIdAutoteka
  property_count: 1
  slug: avito-request-teaser-by-vehicle-id-autoteka
- name: RequestValuationBySpecificationResolve
  property_count: 4
  slug: avito-request-valuation-by-specification-resolve
- name: ResponseGetLeads
  property_count: 2
  slug: avito-response-get-leads
- name: ResponseMonitoringAddVinBucket
  property_count: 1
  slug: avito-response-monitoring-add-vin-bucket
- name: ResponseMonitoringDeleteVinBucket
  property_count: 1
  slug: avito-response-monitoring-delete-vin-bucket
- name: ResponseMonitoringGetRegActions
  property_count: 2
  slug: avito-response-monitoring-get-reg-actions
- name: ResponseMonitoringRemoveVinBucket
  property_count: 1
  slug: avito-response-monitoring-remove-vin-bucket
- name: ResponseOperationsHistory
  property_count: 1
  slug: avito-response-operations-history
- name: Информация о резюме v2
  property_count: 12
  slug: avito-resume2-0
- name: SandboxCancelAnnouncementReply
  property_count: 2
  slug: avito-sandbox-cancel-announcement-reply
- name: SandboxCancelAnnouncementRequest
  property_count: 3
  slug: avito-sandbox-cancel-announcement-request
- name: SandboxCreateAnnouncementReply
  property_count: 2
  slug: avito-sandbox-create-announcement-reply
- name: SandboxCreateAnnouncementRequest
  property_count: 8
  slug: avito-sandbox-create-announcement-request
- name: sendImageMessageRequestBody
  property_count: 1
  slug: avito-send-image-message-request-body
- name: sendMessageRequestBody
  property_count: 2
  slug: avito-send-message-request-body
- name: setCourierDeliveryRangeRequest
  property_count: 8
  slug: avito-set-courier-delivery-range-request
- name: SpendingsRequest
  property_count: 5
  slug: avito-spendings-request
- name: SpendingsResponse
  property_count: 1
  slug: avito-spendings-response
- name: statsMetric
  property_count: 0
  slug: avito-stats-metric
- name: statsMetricsGrouping
  property_count: 0
  slug: avito-stats-metrics-grouping
- name: statsSpendingsGrouping
  property_count: 0
  slug: avito-stats-spendings-grouping
- name: stockEditResult
  property_count: 1
  slug: avito-stock-edit-result
- name: stocksInfoResult
  property_count: 1
  slug: avito-stocks-info-result
- name: targetTaskId
  property_count: 1
  slug: avito-target-task-id
- name: TariffInfo
  property_count: 2
  slug: avito-tariff-info
- name: TeaserResponse
  property_count: 3
  slug: avito-teaser-response
- name: transactionId
  property_count: 0
  slug: avito-transaction-id
- name: transactionStatus
  property_count: 0
  slug: avito-transaction-status
- name: UpdatePriceRequest
  property_count: 1
  slug: avito-update-price-request
- name: UpdatePriceResponse
  property_count: 1
  slug: avito-update-price-response
- name: UpdateTermsReply
  property_count: 2
  slug: avito-update-terms-reply
- name: UpdateTermsRequest
  property_count: 0
  slug: avito-update-terms-request
- name: UploadAutoloadV4
  property_count: 7
  slug: avito-upload-autoload-v4
- name: UploadItemAutoloadV4
  property_count: 8
  slug: avito-upload-item-autoload-v4
- name: UserInfoSelf
  property_count: 6
  slug: avito-user-info-self
- name: V1CreateAccountIn
  property_count: 9
  slug: avito-v1-create-account-in
- name: V1CreateAdvertiserIn
  property_count: 9
  slug: avito-v1-create-advertiser-in
- name: V1CreateContractIn
  property_count: 12
  slug: avito-v1-create-contract-in
- name: V1CreateNonPayerAccountIn
  property_count: 2
  slug: avito-v1-create-non-payer-account-in
- name: V1GetCreativesStatisticIn
  property_count: 3
  slug: avito-v1-get-creatives-statistic-in
- name: V1GetGroupsStatisticIn
  property_count: 3
  slug: avito-v1-get-groups-statistic-in
- name: VacancyCreate
  property_count: 53
  slug: avito-vacancy-create
- name: VacancyUpdate
  property_count: 50
  slug: avito-vacancy-update
- name: VacancyV2Create
  property_count: 48
  slug: avito-vacancy-v2-create
- name: Информация о вакансии v2
  property_count: 14
  slug: avito-vacancy2-0
- name: webhookSubscribeRequestBody
  property_count: 1
  slug: avito-webhook-subscribe-request-body
jsonld:
- class_count: 120
  name: Avito Context
  property_count: 239
  slug: avito-context
layout: provider
modified: '2026-10-06'
name: Avito
nav: Providers
network: true
overview: 'Avito publishes 25 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Access API, Ads API, ApplicationAccess API, and 48 more. Tagged areas include Company, Consumer, Classifieds, Marketplace, and E-Commerce.


  The Avito catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Avito''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, changelog, support, and 53 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 1
  name: Avito Rate Limits
  slug: avito-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Avito API Rules
  rule_count: 60
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 17
  slug: avito-rules
scopes:
- name: Avito Scopes
  scope_count: 26
  slug: avito-scopes
  summary_line: 26 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 62.1
    discoverability: 78.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/avito/avito-2026-07-25T201949.png
security:
- kind: authentication
  name: Avito Authentication
  slug: avito-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Avito Domain Security
  slug: avito-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Publish listings via Avito Autoload feed
  slug: avito-autoload-feed
  url: https://artifacts.apis.io/avito/skills/avito-autoload-feed.md
- name: Manage Avito listings and pricing
  slug: avito-manage-listings
  url: https://artifacts.apis.io/avito/skills/avito-manage-listings.md
- name: Respond to buyers in Avito Messenger
  slug: avito-respond-in-messenger
  url: https://artifacts.apis.io/avito/skills/avito-respond-in-messenger.md
slug: avito
tags:
- Company
- Consumer
- Classifieds
- Marketplace
- E-Commerce
- Real Estate
- Automotive
- Job
- Advertising
- Messaging
- Delivery
- Russia
website: https://www.avito.ru
---
