---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: rewio-ru Agentic Access
  operation_count: 53
  slug: rewio-ru-agentic-access
  summary_line: 53 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: 'Агрегированная аналитика по отзывам объекта: сводка и динамика.'
  name: rewio-ru Analytics API
  phrasing_intents:
  - id: get_ratings_history_v3_v3_ratings_history_get
    intent: Track how ratings changed on each link
    question: How has the rating on each of my object's links changed over time?
  - id: get_analytics_v3_v3_analytics_get
    intent: Get summary review analytics
    question: What is the overall review sentiment and volume for my object?
  - id: get_timeseries_v3_v3_analytics_timeseries_get
    intent: Chart review volume over time
    question: How has the number of reviews on my object changed day by day?
  phrasing_ops: 3
  slug: rewio-ru-analytics-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: 'Жалобы на отзывы: форма площадки, подача и итог. Отзыв называете вы, форму – площадка (Яндекс – текст, 2ГИС – категория и текст, Google – категория).'
  name: rewio-ru Complaints API
  phrasing_intents:
  - id: get_review_complaints_v3_v3_reviews__review_id__complaints_get
    intent: See how to complain about a review
    question: What categories and text does a review complaint form require?
  - id: post_review_complaint_v3_v3_reviews__review_id__complaints_post
    intent: File a complaint about a review
    question: How do I report a fake review on a platform?
  - id: get_complaints_v3_v3_complaints_get
    intent: List my review complaints
    question: Which of my review complaints were accepted or rejected?
  phrasing_ops: 3
  slug: rewio-ru-complaints-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Папки объектов. Позволяют запросить отзывы сразу по нескольким объектам одним параметром `folder_id` – см. `GET /v3/reviews` и `GET /v3/analytics`.
  name: rewio-ru Folders API
  phrasing_intents:
  - id: create_folder_v3_v3_folders_post
    intent: Create a folder
    question: How do I create a folder to group objects?
  - id: list_folders_v3_v3_folders_get
    intent: List folders with their objects
    question: How do I see all folders and the objects inside them?
  - id: get_folder_v3_v3_folders__folder_id__get
    intent: Get a folder and its contents
    question: What objects and subfolders are in a folder?
  - id: update_folder_v3_v3_folders__folder_id__patch
    intent: Rename, move or replace a folder's contents
    question: Can I rename a folder or move it under another parent?
  - id: delete_folder_v3_v3_folders__folder_id__delete
    intent: Delete a folder
    question: How do I delete a folder without touching its objects?
  - id: get_folder_refresh_v3_v3_folders__folder_id__refresh_get
    intent: Check a folder's refresh state
    question: Which objects in a folder are still waiting for a refresh?
  - id: refresh_folder_v3_v3_folders__folder_id__refresh_post
    intent: Refresh a folder's reviews
    question: How do I force a fresh review collection for all objects in a folder?
  phrasing_ops: 7
  slug: rewio-ru-folders-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  conformant_ops: 0
  description: 'Доступность API. Ключ не нужен: оба метода отвечают и без заголовка `X-API-Key`, поэтому им удобно отделять проблему с сетью от проблемы с ключом.'
  name: rewio-ru Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check that the API is up
    question: Is the Rewio API up and responding right now?
  - id: read_health_check_health_read_get
    intent: Check that reading reviews and analytics works
    question: Can my app read reviews and analytics through the API?
  phrasing_ops: 2
  slug: rewio-ru-health-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Скрытие ненужных и закрепление нужных отзывов внутри объекта; сами отзывы не меняются.
  name: rewio-ru hidden & pinned API
  phrasing_intents:
  - id: hide_reviews_v3_v3_objects__object_id__hidden_reviews_post
    intent: Hide reviews on an object
    question: How do I hide a review on my business object?
  - id: unhide_reviews_v3_v3_objects__object_id__hidden_reviews_delete
    intent: Return hidden reviews to an object's feed
    question: How do I bring back reviews that were hidden on my object?
  - id: list_hidden_reviews_v3_v3_objects__object_id__hidden_reviews_get
    intent: List hidden reviews on an object
    question: Which reviews on my object have been hidden?
  - id: set_pinned_reviews_v3_v3_objects__object_id__pinned_reviews_put
    intent: Set the pinned review order
    question: How do I set the exact order of pinned reviews?
  - id: add_pinned_reviews_v3_v3_objects__object_id__pinned_reviews_post
    intent: Pin reviews to an object
    question: How do I pin a new review to the top of my object?
  - id: remove_pinned_reviews_v3_v3_objects__object_id__pinned_reviews_delete
    intent: Unpin selected reviews from an object
    question: How do I stop certain reviews from staying pinned on my object?
  - id: list_pinned_reviews_v3_v3_objects__object_id__pinned_reviews_get
    intent: List pinned reviews on an object
    question: Which reviews are pinned on my object?
  phrasing_ops: 7
  slug: rewio-ru-hidden-pinned-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Ссылки внутри объекта – страницы объекта на площадках, по одной на площадку. Добавление, изменение и удаление ссылок, статус сбора отзывов.
  name: rewio-ru Links API
  phrasing_intents:
  - id: add_links_v3_v3_objects__object_id__links_post
    intent: Add review links to an object
    question: How do I add links to my business object so reviews are collected?
  - id: list_links_v3_v3_objects__object_id__links_get
    intent: List an object's review links
    question: Which review links are connected to my business object?
  - id: update_link_v3_v3_objects__object_id__links__link_id__put
    intent: Rename or pause a review link
    question: Can I rename a review link inside an object?
  - id: remove_link_v3_v3_objects__object_id__links__link_id__delete
    intent: Remove a review link from an object
    question: How do I stop collecting reviews from one link?
  phrasing_ops: 4
  slug: rewio-ru-links-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Объекты – единицы бизнеса, отзывы по которым собираются (филиал, клиника, конкретный специалист). Создание, просмотр, изменение и удаление объектов.
  name: rewio-ru Objects API
  phrasing_intents:
  - id: create_object_v3_v3_objects_post
    intent: Create an object
    question: How do I create a new object to start collecting reviews?
  - id: list_objects_v3_v3_objects_get
    intent: List objects
    question: Which objects have I set up for review collection?
  - id: switch_objects_v3_v3_objects_put
    intent: Turn objects on or off
    question: How do I pause review collection for several objects at once?
  - id: list_object_refresh_v3_v3_objects_refresh_get
    intent: Check refresh status for all objects
    question: Which of my objects can accept an extra review collection run right now?
  - id: get_object_v3_v3_objects__object_id__get
    intent: Get an object
    question: What links and collection status does one object have?
  - id: update_object_v3_v3_objects__object_id__put
    intent: Rename or toggle an object
    question: How do I rename an object?
  - id: delete_object_v3_v3_objects__object_id__delete
    intent: Delete an object
    question: How do I remove an object and its links?
  - id: get_object_refresh_v3_v3_objects__object_id__refresh_get
    intent: Check refresh status for one object
    question: Can I run an extra review collection on one object now?
  phrasing_ops: 9
  slug: rewio-ru-objects-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: 'Ответы на отзывы от лица организации: публикация, замена и удаление. Форма запроса одна для всех площадок.'
  name: rewio-ru Replies API
  phrasing_intents:
  - id: get_reply_v3_v3_reviews__review_id__reply_get
    intent: Check a review reply's status
    question: Has my reply to a review been published on the map yet?
  - id: put_reply_v3_v3_reviews__review_id__reply_put
    intent: Reply to a review
    question: How do I publish a reply to a review on the map?
  - id: delete_reply_v3_v3_reviews__review_id__reply_delete
    intent: Delete a review reply
    question: How do I remove my reply from a review?
  - id: skip_review_v3_v3_reviews__review_id__skip_put
    intent: Mark a review as skipped
    question: How do I mark a review as skipped so I don't reply?
  - id: unskip_review_v3_v3_reviews__review_id__skip_delete
    intent: Restore a skipped review to unanswered
    question: How do I undo marking a review as skipped?
  phrasing_ops: 5
  slug: rewio-ru-replies-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Нормализованные отзывы объекта с фильтрацией, сортировкой и пагинацией.
  name: rewio-ru Reviews API
  phrasing_intents:
  - id: sync_reviews_v3_v3_reviews_sync_get
    intent: Stream changed reviews with a cursor
    question: How do I get only the reviews that changed since my last sync?
  - id: get_reviews_v3_v3_reviews_get
    intent: List reviews for an object or folder
    question: What are the reviews on my business object?
  - id: get_review_v3_v3_reviews__review_id__get
    intent: Get one review by ID
    question: How do I fetch a single review when I have its ID?
  - id: get_ratings_v3_v3_ratings_get
    intent: Get ratings for an object on each platform
    question: What is my object's rating on each review site?
  phrasing_ops: 4
  slug: rewio-ru-reviews-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: Список поддерживаемых площадок отзывов.
  name: rewio-ru Sources API
  phrasing_intents:
  - id: list_sources_v3_v3_sources_get
    intent: List review platforms Rewio scrapes
    question: Which review platforms does Rewio collect from?
  phrasing_ops: 1
  slug: rewio-ru-sources-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: 'Написать в поддержку: вопрос по API, ошибка, просьба. Работает с любым ключом, включая `read_only`. Номер аккаунта, почта и тариф подставляются сами – писать их в тексте не нужно.'
  name: rewio-ru Support API
  phrasing_intents:
  - id: send_support_message_v3_v3_support_message_post
    intent: Contact Rewio support
    question: How do I contact Rewio support with a question?
  phrasing_ops: 1
  slug: rewio-ru-support-api
- baseURL: https://api.rewio.ru
  baseurl_source: declared
  description: 'Вебхуки: уведомления о новых отзывах, новых ответах и завершении сбора. **Быстрый старт:** 1. `POST /v3/webhooks` с `{"target": "https://...", "event_types": ["reviews.new"]}` – создать вебхук. 2. `PO'
  name: rewio-ru Webhooks API
  phrasing_intents:
  - id: list_webhooks_v3_v3_webhooks_get
    intent: List my webhook subscriptions
    question: Which of my webhook subscriptions are active and how many failed deliveries have they had?
  - id: create_webhook_v3_v3_webhooks_post
    intent: Subscribe to new review events
    question: How do I get notified when a new review comes in?
  - id: get_account_secret_v3_v3_webhooks_secret_get
    intent: Get the account webhook secret
    question: What secret do I use to verify webhook signatures?
  - id: rotate_account_secret_v3_v3_webhooks_rotate_secret_post
    intent: Rotate the account webhook secret
    question: How do I rotate the webhook secret so old deliveries stop verifying?
  - id: update_webhook_v3_v3_webhooks__webhook_id__patch
    intent: Change a webhook subscription
    question: Can I change the URL a webhook delivers to?
  - id: delete_webhook_v3_v3_webhooks__webhook_id__delete
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from receiving events?
  - id: test_webhook_v3_v3_webhooks__webhook_id__test_post
    intent: Send a test event to a webhook
    question: How do I check that my webhook URL is reachable and the signature works?
  phrasing_ops: 7
  slug: rewio-ru-webhooks-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/rewio-ru/capabilities/rewio-ru-capability-edges.yml
  title: rewio-ru Business Capability Map
  type: CapabilityMap
  url: capabilities/rewio-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rewio-ru/agentic-access/rewio-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rewio-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rewio-ru/rules/rewio-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/rewio-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/rewio-ru/json-ld/rewio-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rewio-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/rewio-ru/vocabulary/rewio-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rewio-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rewio-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rewio-ru/data-model/rewio-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rewio-ru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rewio-ru/authentication/rewio-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rewio-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/rewio-ru/errors/rewio-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rewio-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rewio-ru/conformance/rewio-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rewio-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rewio-ru/llms/rewio-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rewio-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/rewio-ru/hosts/rewio-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rewio-ru-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rewio.ru/
- group: start
  title: ''
  type: Login
  url: https://app.rewio.ru/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rewio.ru**\n\n
- group: auth
  href: https://artifacts.apis.io/rewio-ru/security/rewio-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewio-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rewio.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://api.rewio.ru/v2/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.rewio.ru/v2/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://rewio.ru/api-otzyvov/
- group: commercial
  title: ''
  type: Pricing
  url: https://rewio.ru/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rewio.ru/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:info@rewio.ru
- group: other
  href: https://artifacts.apis.io/rewio-ru/privacy/rewio-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rewio-ru-privacy-policy.yml
created: '2026-10-31'
description: Rewio provides a review aggregation service and API for collecting reviews from Yandex Maps, 2GIS, Google and over 35 other platforms. It gathers reviews multiple times per day, offers response publishing, complaint handling, and analytics. Pricing starts from 48 RUB per object per month.
image: https://rewio.ru/logo.png
json_schemas:
- name: AccountSecretResponse
  property_count: 2
  slug: rewio-ru-account-secret-response
- name: AnalyticsResponseV3
  property_count: 4
  slug: rewio-ru-analytics-response-v3
- name: BulkLinksResponseV3
  property_count: 2
  slug: rewio-ru-bulk-links-response-v3
- name: ComplaintV3
  property_count: 11
  slug: rewio-ru-complaint-v3
- name: FolderWriteV3
  property_count: 10
  slug: rewio-ru-folder-write-v3
- name: LinkInputV3
  property_count: 3
  slug: rewio-ru-link-input-v3
- name: LinkRemoveResponseV3
  property_count: 3
  slug: rewio-ru-link-remove-response-v3
- name: LinkUpdateV3
  property_count: 2
  slug: rewio-ru-link-update-v3
- name: LinkV3
  property_count: 11
  slug: rewio-ru-link-v3
- name: ObjectRefreshV3
  property_count: 11
  slug: rewio-ru-object-refresh-v3
- name: ObjectV3
  property_count: 9
  slug: rewio-ru-object-v3
- name: ReplyStateV3
  property_count: 5
  slug: rewio-ru-reply-state-v3
- name: ReturnAll[LinkV3]
  property_count: 1
  slug: rewio-ru-return-all-link-v3
- name: ReturnAll[RatingHistoryV3]
  property_count: 1
  slug: rewio-ru-return-all-rating-history-v3
- name: ReturnAll[SourceV3]
  property_count: 1
  slug: rewio-ru-return-all-source-v3
- name: ReturnAll[WebhookV3]
  property_count: 1
  slug: rewio-ru-return-all-webhook-v3
- name: ReviewV3
  property_count: 28
  slug: rewio-ru-review-v3
- name: SupportAccepted
  property_count: 1
  slug: rewio-ru-support-accepted
- name: SupportMessage
  property_count: 3
  slug: rewio-ru-support-message
- name: TestSubscriptionResponse
  property_count: 2
  slug: rewio-ru-test-subscription-response
- name: TimeseriesResponseV3
  property_count: 3
  slug: rewio-ru-timeseries-response-v3
- name: WebhookCreateV3
  property_count: 5
  slug: rewio-ru-webhook-create-v3
- name: WebhookUpdateV3
  property_count: 6
  slug: rewio-ru-webhook-update-v3
- name: WebhookV3
  property_count: 11
  slug: rewio-ru-webhook-v3
jsonld:
- class_count: 80
  name: Rewio Ru Context
  property_count: 158
  slug: rewio-ru-context
layout: provider
modified: '2026-10-31'
name: rewio-ru
nav: Providers
network: true
overview: 'rewio-ru publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Analytics API, Complaints API, Folders API, and 9 more. Tagged areas include Reviews, Aggregation, Russian, and Maps.


  The rewio-ru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rewio-ru''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 18 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: rewio-ru API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: rewio-ru-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.48
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rewio-ru/rewio-ru-2026-11-03T142345.png
security:
- kind: authentication
  name: rewio-ru Authentication
  slug: rewio-ru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: rewio-ru Domain Security
  slug: rewio-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: create-object
  slug: rewio-ru-create-object
  url: https://artifacts.apis.io/rewio-ru/skills/rewio-ru-create-object.md
- name: get-reviews
  slug: rewio-ru-get-reviews
  url: https://artifacts.apis.io/rewio-ru/skills/rewio-ru-get-reviews.md
slug: rewio-ru
tags:
- Reviews
- Aggregation
- Russian
- Maps
website: https://rewio.ru/
---
