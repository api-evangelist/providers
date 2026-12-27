---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.uchecker.net
  baseurl_source: declared
  description: Вход, регистрация, управление JWT-токенами и API ключами, привязка Telegram
  name: uChecker Аутентификация API
  phrasing_intents:
  - id: AuthController_login
    intent: Войти в аккаунт по email и паролю
    question: Как получить JWT токен для работы с API, если у меня есть email и пароль?
  - id: AuthController_refresh
    intent: Обновить JWT токены по refresh token
    question: Как продлить сессию без повторного ввода пароля?
  - id: AuthController_telegramLogin
    intent: Войти через Telegram
    question: Как войти в аккаунт, если он привязан к Telegram?
  - id: AuthController_forgotPassword
    intent: Запросить сброс пароля
    question: Как сбросить пароль, если я забыл его?
  - id: AuthController_resetPassword
    intent: Установить новый пароль по токену
    question: Как установить новый пароль, получив токен из письма?
  - id: AuthController_resetApiKey
    intent: Сбросить API ключ
    question: Как сбросить API ключ, если он скомпрометирован?
  - id: AuthController_initiateLinkTelegram
    intent: Инициировать привязку Telegram
    question: Как начать привязку Telegram-аккаунта к веб-аккаунту?
  - id: AuthController_confirmLink
    intent: Подтвердить привязку Telegram (бот)
    question: Как Telegram бот подтверждает привязку аккаунта по request_id?
  phrasing_ops: 21
  slug: uchecker-default-api
- baseURL: https://api.uchecker.net
  baseurl_source: declared
  description: Проверка email-адресов, управление задачами валидации, получение и скачивание результатов
  name: uChecker Валидация Email API
  phrasing_intents:
  - id: ValidationController_validateSingle
    intent: Validate one email address
    question: How do I check whether a single email address actually exists?
  - id: ValidationController_validateBulk
    intent: Validate a batch of email addresses
    question: Can I check a whole list of email addresses for validity in one request?
  - id: ValidationController_getTask
    intent: Check the progress of a validation task
    question: How far along is my email validation task?
  - id: ValidationController_getTaskResults
    intent: Get the results of a completed validation task
    question: What were the results of a validation task I already ran?
  - id: ValidationController_downloadCsv
    intent: Download validation results as a CSV file
    question: Can I download the validation results as a CSV file to import into Excel?
  - id: ValidationController_downloadTaskResults
    intent: Download validation results as a ZIP file
    question: Can I download valid and invalid email lists separately in a ZIP archive?
  - id: ValidationController_getTaskAnalytics
    intent: Get validation analytics for a task
    question: What percentage of the emails in my validation task actually delivered?
  - id: ValidationController_getTasks
    intent: List all validation tasks
    question: What email validation tasks have I run on my account?
  phrasing_ops: 10
  slug: uchecker-email-api
- baseURL: https://api.uchecker.net
  baseurl_source: declared
  description: 'Программный интерфейс для ESP-провайдеров: расчёт стоимости и автоматическое создание аккаунтов с зачислением кредитов'
  name: uChecker ESP Провайдеры API
  phrasing_intents:
  - id: EspController_getPrice
    intent: Calculate the cost of email credits
    question: How much does it cost to validate a batch of email addresses?
  - id: EspController_provisionAccount
    intent: Provision an ESP account or top up credits
    question: How do I create a new UChecker account for a user after she pays?
  phrasing_ops: 2
  slug: uchecker-esp-api
artifact_total: 14
asyncapis:
- description: ''
  name: Uchecker Webhooks
  slug: uchecker-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.uchecker.net/
- group: other
  href: https://artifacts.apis.io/uchecker/capabilities/uchecker-capability-edges.yml
  title: uChecker Business Capability Map
  type: CapabilityMap
  url: capabilities/uchecker-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/uchecker/security/uchecker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uchecker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uchecker/authentication/uchecker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uchecker-authentication.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.uchecker.net/mcp
- group: agent
  href: https://artifacts.apis.io/uchecker/mcp/uchecker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uchecker-mcp.yml
- group: build
  href: https://artifacts.apis.io/uchecker/mcp/uchecker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/uchecker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/uchecker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/uchecker/llms/uchecker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uchecker-llms.txt
- group: design
  href: https://artifacts.apis.io/uchecker/conventions/uchecker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uchecker-conventions.yml
- group: design
  href: https://artifacts.apis.io/uchecker/conventions/uchecker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uchecker-conventions.yml
- group: design
  href: https://artifacts.apis.io/uchecker/errors/uchecker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uchecker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uchecker/asyncapi/uchecker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uchecker-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uchecker/data-model/uchecker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uchecker-data-model.yml
- group: design
  href: https://artifacts.apis.io/uchecker/conformance/uchecker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uchecker-conformance.yml
- group: design
  href: https://artifacts.apis.io/uchecker/lifecycle/uchecker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uchecker-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uchecker/rate-limits/uchecker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uchecker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uchecker/plans/uchecker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uchecker-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/uchecker/packages/uchecker-packages.yml
  title: ''
  type: Packages
  url: packages/uchecker-packages.yml
- group: start
  title: ''
  type: Console
  url: https://api.uchecker.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.uchecker.net/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.uchecker.net/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://uchecker.net/en#tariffs
- group: start
  title: ''
  type: SignUp
  url: https://app.uchecker.net
- group: operate
  title: ''
  type: Support
  url: https://t.me/goodsam911
- group: company
  title: ''
  type: Blog
  url: https://uchecker.net/blog-en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uchecker.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uchecker.net/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/uchecker/terms/uchecker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uchecker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uchecker/privacy/uchecker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uchecker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uchecker/eligibility/uchecker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uchecker-eligibility.yml
created: '2026-08-16'
description: Russian-language email-validation platform offering bulk and single email verification (SMTP mailbox existence, MX/DNS, catch-all, disposable, role-based, spam-trap/blacklist checks) plus free DNS/email tools. Access via REST API, a hosted MCP server, web dashboard, and Telegram bot.
finops:
- has_sources: true
  method: derived
  name: uChecker Finops
  primary_unit: addresses
  service_category: ''
  slug: uchecker-finops
  template: false
image: https://uchecker.net/images/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: uChecker MCP Server
  slug: mcp
modified: '2026-08-16'
name: uChecker
nav: Providers
network: true
overview: 'uChecker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Аутентификация API, Валидация Email API, and ESP Провайдеры API. Tagged areas include Email Verification, Email, SMTP, DNS, and Deliverability.


  The uChecker catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  uChecker''s developer surface includes authentication, developer console, API reference, documentation, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: uChecker Plans Pricing
  plan_count: 11
  slug: uchecker-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: uChecker Rate Limits
  slug: uchecker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: uChecker API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 7
  slug: uchecker-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.36
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 47.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uchecker/uchecker-2026-08-17T082530.png
security:
- kind: authentication
  name: uChecker Authentication
  slug: uchecker-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: uChecker Domain Security
  slug: uchecker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Audit credit spend and job history
  slug: uchecker-audit-credit-spend
  url: https://artifacts.apis.io/uchecker/skills/uchecker-audit-credit-spend.md
- name: Clean a mailing list in bulk
  slug: uchecker-clean-a-mailing-list
  url: https://artifacts.apis.io/uchecker/skills/uchecker-clean-a-mailing-list.md
- name: Validate a single email address
  slug: uchecker-validate-a-single-email
  url: https://artifacts.apis.io/uchecker/skills/uchecker-validate-a-single-email.md
slug: uchecker
tags:
- Email Verification
- Email
- SMTP
- DNS
- Deliverability
- MX
- SPF
- DKIM
- DMARC
- MCP
- Agent-Native
- Data Quality
website: https://www.uchecker.net/
---
