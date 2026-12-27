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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SwapWallet Agentic Access
  operation_count: 18
  slug: swapwallet-app-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://swapwallet.app/api
  baseurl_source: declared
  description: 'با استفاده از این APIها می‌توانید قیمت لحظه‌ای توکن‌ها را دریافت کرده و عملیات سواپ (تبدیل توکن به توکن) را انجام دهید. ## قیمت‌های لحظه‌ای نام هر جفت قیمتی به‌صورت `TOKEN/QUOTE` نمایش داده می‌شود؛ مث'
  name: SwapWallet بازار API
  slug: swapwallet-app-default-api
- baseURL: https://swapwallet.app/api
  baseurl_source: declared
  description: '## Deposit Detector اگر می‌خواهید هر واریز کریپتو به حساب سواپ‌ولت خود را تشخیص دهید، نیازی به درگیر شدن با بلاکچین ندارید. کافی است این endpoint را هر ۱ دقیقه یک‌بار فراخوانی کنید. واریز دریافتی از د'
  name: SwapWallet Examples API
  slug: swapwallet-app-examples-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/swapwallet-app/capabilities/swapwallet-app-capability-edges.yml
  title: SwapWallet Business Capability Map
  type: CapabilityMap
  url: capabilities/swapwallet-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swapwallet-app/agentic-access/swapwallet-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swapwallet-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/swapwallet-app/rules/swapwallet-app-rules.yml
  title: ''
  type: Spectral
  url: rules/swapwallet-app-rules.yml
- group: design
  href: https://artifacts.apis.io/swapwallet-app/json-ld/swapwallet-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swapwallet-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/swapwallet-app/vocabulary/swapwallet-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swapwallet-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swapwallet-app/data-model/swapwallet-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swapwallet-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/swapwallet-app/changelog/swapwallet-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swapwallet-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/swapwallet-app/authentication/swapwallet-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swapwallet-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/swapwallet-app/errors/swapwallet-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swapwallet-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swapwallet-app/conformance/swapwallet-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swapwallet-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swapwallet-app/llms/swapwallet-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swapwallet-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/swapwallet-app/well-known/swapwallet-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swapwallet-app-security.txt
- group: auth
  href: https://artifacts.apis.io/swapwallet-app/well-known/swapwallet-app-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swapwallet-app-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/swapwallet-app/well-known/swapwallet-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swapwallet-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/swapwallet-app/hosts/swapwallet-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swapwallet-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swapwallet.app/terms
- group: operate
  title: ''
  type: Support
  url: https://swapwallet.app/support
- group: auth
  title: ''
  type: Security
  url: https://swapwallet.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swapwallet.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SwapWallet
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.swapwallet.app/
- group: operate
  title: ''
  type: ChangeLog
  url: https://swapwallet.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://swapwallet.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://swapwallet.app/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swapwallet.app/
- group: auth
  href: https://artifacts.apis.io/swapwallet-app/security/swapwallet-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swapwallet-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swapwallet-app/security/swapwallet-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swapwallet-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swapwallet.app/
created: '2026-11-25'
description: SwapWallet ارائه‌دهندهٔ یک برنامهٔ ترکیبی کیف‌پول و صرافی دیجیتال است که به کاربران امکان خرید، فروش، تبدیل و ارسال رمزارزها را می‌دهد. کاربران می‌توانند با تومان یا تتر دارایی‌های خود را خریداری کرده، به‌سرعت به رمزارز دیگر تبدیل کنند و انتقال‌های داخلی بین کاربران SwapWallet را به‌صورت رایگان انجام دهند. علاوه بر این، سرویس فروشگاه داخلی امکان خرید گیفت‌کارت، اشتراک‌های آنلاین و سهام توکنیزه‌شده را با استفاده از موجودی رمزارزی یا تومانی فراهم می‌کند.
image: https://swapwallet.app/landing/og/home.jpg
json_schemas:
- name: CryptoWithdrawRequest
  property_count: 7
  slug: swapwallet-app-crypto-withdraw-request
- name: FiatWithdrawRequest
  property_count: 4
  slug: swapwallet-app-fiat-withdraw-request
- name: OtcSwapRequest
  property_count: 4
  slug: swapwallet-app-otc-swap-request
- name: PayInvoiceRequest
  property_count: 2
  slug: swapwallet-app-pay-invoice-request
- name: TelegramAdsRechargeRequest
  property_count: 2
  slug: swapwallet-app-telegram-ads-recharge-request
- name: WithdrawConfigResponseWrapper
  property_count: 2
  slug: swapwallet-app-withdraw-config-response-wrapper
jsonld:
- class_count: 73
  name: Swapwallet App Context
  property_count: 101
  slug: swapwallet-app-context
layout: provider
modified: '2026-11-25'
name: SwapWallet
nav: Providers
network: true
overview: 'SwapWallet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: بازار API and Examples API.


  The SwapWallet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SwapWallet''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SwapWallet API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: swapwallet-app-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SwapWallet Authentication
  slug: swapwallet-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SwapWallet Domain Security
  slug: swapwallet-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SwapWallet Vulnerability Disclosure
  slug: swapwallet-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swapwallet-app
website: https://swapwallet.app/
---
