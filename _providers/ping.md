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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ping++ REST payments API — create and query Charges, Refunds, Transfers (enterprise payouts), Red Envelopes, Orders, Users, Recharges, Withdrawals, Coupons and Royalties across WeChat Pay, Alipay, Uni
  name: Ping++ Payments API
  slug: ping-payments-api
artifact_total: 7
asyncapis:
- description: ''
  name: Ping Webhooks
  slug: ping-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.pingxx.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pingxx.com/docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.pingxx.com/docs/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pingxx.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pingxx.com/docs/overview/
- group: operate
  title: ''
  type: Support
  url: https://help.pingxx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pingxx.com/news.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PingPlusPlus
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pingxx.com/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://passport.pingxx.com/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.pingxx.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pingxx.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pingxx.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pingxx.com
- group: auth
  href: https://artifacts.apis.io/ping/authentication/ping-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ping-authentication.yml
- group: design
  href: https://artifacts.apis.io/ping/conventions/ping-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ping-conventions.yml
- group: design
  href: https://artifacts.apis.io/ping/errors/ping-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ping-error-codes.yml
- group: build
  href: https://artifacts.apis.io/ping/errors/ping-error-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ping-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ping/asyncapi/ping-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ping-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ping/lifecycle/ping-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ping-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ping/changelog/ping-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ping-changelog.yml
- group: build
  href: https://artifacts.apis.io/ping/packages/ping-packages.yml
  title: ''
  type: Packages
  url: packages/ping-packages.yml
- group: build
  href: https://artifacts.apis.io/ping/packages/ping-packages.yml
  title: ''
  type: SDKs
  url: packages/ping-packages.yml
- group: agent
  href: https://artifacts.apis.io/ping/mcp/ping-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ping-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ping/llms/ping-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ping-llms.txt
- group: design
  href: https://artifacts.apis.io/ping/data-model/ping-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ping-data-model.yml
- group: start
  href: https://artifacts.apis.io/ping/sandbox/ping-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ping-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ping/security/ping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ping-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ping/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ping/terms/ping-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ping-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ping/privacy/ping-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ping-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ping/eligibility/ping-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ping-eligibility.yml
created: '2026-07-17'
description: Ping++ (品牌运营方为上海简米网络科技有限公司 / Shanghai Jianmi Network Technology Co., Ltd.) is a Chinese aggregated-payment ("聚合支付") platform that gives merchants a single REST API and multi-platform SDKs to accept payments across WeChat Pay, Alipay, UnionPay, bank cards and other channels, plus compliant profit-sharing / split-settlement (分账), enterprise payouts (企业付款 / Transfers), red envelopes, member account systems and multi-tier merchant systems. The Stripe-inspired API is REST, JSON, HTTP Basic authenticated with an API Key, and organised around Charge, Refund, Transfer, Order, User, Recharge, Withdrawal, Coupon and Royalty objects, with cursor pagination, metadata, webhooks and a dated changelog. This profile was seeded as a venture-portfolio lead (General Catalyst, Ribbit Capital) and enriched from Ping++'s public developer surface.
image: https://www.pingxx.com/assets/img/logo-black.svg
layout: provider
modified: '2026-07-20'
name: Ping++
nav: Providers
network: true
overview: 'Ping++ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Aggregated Payment, Fintech, and Payment Gateway.


  The Ping++ catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ping++''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
random_paper: 30
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 45.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.46
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 44.5
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ping/ping-2026-08-17T081244.png
security:
- kind: authentication
  name: Ping++ Authentication
  slug: ping-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ping++ Domain Security
  slug: ping-domain-security
  summary_line: TLSv1.2
skill_count: 3
skills:
- name: Accept a payment (create and confirm a Charge)
  slug: ping-accept-a-payment
  url: https://artifacts.apis.io/ping/skills/ping-accept-a-payment.md
- name: Send an enterprise payout (Transfer)
  slug: ping-enterprise-payout
  url: https://artifacts.apis.io/ping/skills/ping-enterprise-payout.md
- name: Refund a charge and reconcile
  slug: ping-refund-a-charge
  url: https://artifacts.apis.io/ping/skills/ping-refund-a-charge.md
slug: ping
tags:
- Company
- Payments
- Aggregated Payment
- Fintech
- Payment Gateway
- Split Settlement
- WeChat Pay
- Alipay
- Union Pay
- China
- Payouts
website: https://www.pingxx.com
---
