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
    cli: quarter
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mystars.tg
  baseurl_source: declared
  description: The MyStars FaaS — Fulfilment API API from MyStars FaaS — 0 operation(s) for mystars faas — fulfilment api.
  name: MyStars FaaS MyStars FaaS — Fulfilment API
  slug: mystars-mystars-faas-fulfilment-api-api
- baseURL: https://api.mystars.tg
  baseurl_source: declared
  description: Create, inspect, list and cancel fulfilment orders.
  name: MyStars FaaS Orders API
  phrasing_intents:
  - id: createOrder
    intent: Buy Telegram Stars or Premium for a user
    question: How do I buy Telegram Stars for a Telegram username?
  - id: listOrders
    intent: List my fulfilment orders
    question: Which Telegram Stars or Premium orders have I placed?
  - id: getOrder
    intent: Get one fulfilment order
    question: Has the Telegram Stars order I placed been paid for yet?
  - id: cancelOrder
    intent: Cancel an unpaid fulfilment order
    question: Can I cancel a Telegram Stars order before it's paid?
  phrasing_ops: 4
  slug: mystars-orders-api
- baseURL: https://api.mystars.tg
  baseurl_source: declared
  description: Quote a price; list supported payment currencies and products.
  name: MyStars FaaS Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Quote a price for Stars or Premium
    question: How much will it cost to buy 1000 Stars in USDT?
  - id: getPricingBatch
    intent: Quote prices for many Stars quantities
    question: Can I get prices for a whole pack of Stars quantities in one call?
  - id: listCurrencies
    intent: List payment currencies
    question: Which payment currencies can I use to buy Stars?
  - id: listProducts
    intent: List available products
    question: What products can I sell, and what quantities or months are allowed?
  phrasing_ops: 4
  slug: mystars-pricing-api
- baseURL: https://api.mystars.tg
  baseurl_source: declared
  description: Resolve a recipient and check delivery eligibility before ordering.
  name: MyStars FaaS Recipients API
  phrasing_intents:
  - id: checkRecipient
    intent: Check whether a Telegram user can receive Stars or Premium
    question: Can I check whether a Telegram username can receive Stars before placing an order?
  phrasing_ops: 1
  slug: mystars-recipients-api
artifact_total: 16
asyncapis:
- description: ''
  name: Mystars Webhooks
  slug: mystars-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mystars/capabilities/mystars-capability-edges.yml
  title: MyStars FaaS Business Capability Map
  type: CapabilityMap
  url: capabilities/mystars-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mystars.tg/
- group: auth
  href: https://artifacts.apis.io/mystars/security/mystars-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mystars-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mystars/security/mystars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mystars-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mystars/authentication/mystars-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mystars-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mystars/security/mystars-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mystars-vulnerability-disclosure.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mystars.tg/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mystars.tg/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mystars.tg/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mystars.tg/developers
- group: operate
  title: ''
  type: Support
  url: https://t.me/Mystars_support_bot
- group: company
  title: ''
  type: Blog
  url: https://mystars.tg/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MyStars-tg
- group: commercial
  title: ''
  type: Pricing
  url: https://mystars.tg/developers
- group: start
  title: ''
  type: SignUp
  url: https://t.me/my_stars_tg_bot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mystars.tg/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mystars.tg/privacy
- group: build
  href: https://artifacts.apis.io/mystars/packages/mystars-packages.yml
  title: ''
  type: Packages
  url: packages/mystars-packages.yml
- group: build
  href: https://artifacts.apis.io/mystars/packages/mystars-packages.yml
  title: ''
  type: SDKs
  url: packages/mystars-packages.yml
- group: build
  href: https://artifacts.apis.io/mystars/cli/mystars-cli.yml
  title: ''
  type: CLI
  url: cli/mystars-cli.yml
- group: agent
  href: https://artifacts.apis.io/mystars/well-known/mystars-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mystars-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mystars/well-known/mystars-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mystars-security.txt
- group: agent
  href: https://artifacts.apis.io/mystars/llms/mystars-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mystars-llms.txt
- group: other
  href: https://artifacts.apis.io/mystars/overlays/mystars-faas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mystars-faas-overlay.yaml
- group: design
  href: https://artifacts.apis.io/mystars/conformance/mystars-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mystars-conformance.yml
- group: design
  href: https://artifacts.apis.io/mystars/errors/mystars-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mystars-problem-types.yml
- group: build
  href: https://artifacts.apis.io/mystars/errors/mystars-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/mystars-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/mystars/lifecycle/mystars-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mystars-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mystars/conventions/mystars-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mystars-conventions.yml
- group: design
  href: https://artifacts.apis.io/mystars/conventions/mystars-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mystars-conventions.yml
- group: operate
  href: https://artifacts.apis.io/mystars/changelog/mystars-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mystars-changelog.yml
- group: design
  href: https://artifacts.apis.io/mystars/data-model/mystars-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mystars-data-model.yml
- group: design
  href: https://artifacts.apis.io/mystars/asyncapi/mystars-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mystars-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mystars/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/mystars/examples/mystars-examples.yml
  title: ''
  type: Examples
  url: examples/mystars-examples.yml
- group: commercial
  href: https://artifacts.apis.io/mystars/plans/mystars-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mystars-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mystars/rate-limits/mystars-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mystars-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mystars/terms/mystars-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mystars-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mystars/privacy/mystars-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mystars-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mystars/eligibility/mystars-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mystars-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mystars/ai-preferences/mystars-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mystars-ai-preferences.yml
created: '2026-07-12'
description: MyStars FaaS is a public B2B fulfilment API for buying and reselling Telegram Stars and Telegram Premium, delivered to any Telegram @username and settled on-chain in GRAM (ex TON) or USDT on the TON network. Integrators quote an all-in price, check that a recipient can receive the item, create an idempotent order, and pay the returned treasury address with the order id as the transfer memo; MyStars fulfils the delivery through Fragment and confirms it with an HMAC-signed webhook. The model is non-custodial and no-KYC — there is no prepaid balance and no card processor, and a flat 5% margin is already included in every quote. Official TypeScript and Python SDKs, plus a CLI, ship on npm and PyPI.
finops:
- has_sources: true
  method: derived
  name: MyStars FaaS Finops
  primary_unit: order
  service_category: ''
  slug: mystars-finops
  template: false
image: https://mystars.tg/icon.png
layout: provider
modified: '2026-08-27'
name: MyStars FaaS
nav: Providers
network: true
overview: 'MyStars FaaS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MyStars FaaS — Fulfilment API, Orders API, Pricing API, and 1 more. Tagged areas include Telegram, Telegram Stars, Telegram Premium, Payments, and Cryptocurrency.


  The MyStars FaaS catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MyStars FaaS''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: MyStars FaaS Plans Pricing
  plan_count: 1
  slug: mystars-plans-pricing
- name: MyStars FaaS Price Estimates
  plan_count: 0
  slug: mystars-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: MyStars FaaS Rate Limits
  slug: mystars-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: MyStars FaaS API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: mystars-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.77
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 71.4
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 64.3
  previous_composite: 66.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mystars/mystars-2026-09-02T150711.png
security:
- kind: authentication
  name: MyStars FaaS Authentication
  slug: mystars-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MyStars FaaS Domain Security
  slug: mystars-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyStars FaaS Vulnerability Disclosure
  slug: mystars-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: mystars-buy-telegram-stars
  slug: mystars-buy-telegram-stars
  url: https://artifacts.apis.io/mystars/skills/mystars-buy-telegram-stars.md
- name: mystars-gift-telegram-premium
  slug: mystars-gift-telegram-premium
  url: https://artifacts.apis.io/mystars/skills/mystars-gift-telegram-premium.md
- name: mystars-track-order-and-reversals
  slug: mystars-track-order-and-reversals
  url: https://artifacts.apis.io/mystars/skills/mystars-track-order-and-reversals.md
slug: mystars
tags:
- Telegram
- Telegram Stars
- Telegram Premium
- Payments
- Cryptocurrency
- TON
- Fulfilment
- Blockchain
- Digital Goods
- Reseller API
website: https://www.mystars.tg/
---
