---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The MoMo All-in-One (AIO v2) merchant payment gateway. One integration covers MoMo e-wallet, domestic ATM card, credit card, Apple Pay, Google Pay, Buy Now Pay Later, Quick Pay POS scanner, collection
  name: MoMo All-in-One Payment Gateway (AIO v2)
  slug: aio-payment-gateway
- description: 'Server-to-server API for operating a MoMo Business Page: list and read managed pages, update page detail, images, logo, opening times, utilities and ambiences, publish and read posts and their comment'
  name: MoMo Business Page OpenAPI
  slug: business-page-openapi
- description: API for creating and distributing promotion campaigns and voucher codes to MoMo users, and for reconciling redemption. Create and update campaigns, upload voucher codes by file, query campaign and vou
  name: MoMo Voucher Distribution API
  slug: voucher-distribution
- description: The M_Service Open Platform server-to-server API used by Mini Apps embedded in the MoMo app. Exchange a user authorisation code for a short-lived access token, read the user profile fields the user co
  name: MoMo Mini App Open API
  slug: mini-app-open-api
artifact_total: 11
asyncapis:
- description: ''
  name: Momo Webhooks
  slug: momo-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/momo/security/momo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.momo.vn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.momo.vn/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.momo.vn/v3/docs/payment/guides/home/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.momo.vn/v3/docs/payment/api/wallet/onetime/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.momo.vn/v3/docs/payment/onboarding/integration-process/
- group: operate
  title: ''
  type: Support
  url: https://developers.momo.vn/v3/docs/app-center/technical-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.momo.vn/hoi-dap
- group: company
  title: ''
  type: Blog
  url: https://www.momo.vn/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/momo-wallet
- group: start
  title: ''
  type: SignUp
  url: https://business.momo.vn/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.momo.vn/dieu-khoan-dieu-le
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.momo.vn/chinh-sach-quyen-rieng-tu
- group: build
  title: ''
  type: Postman
  url: https://developers.momo.vn/v3/docs/payment/api/other/postman/
- group: build
  href: https://artifacts.apis.io/momo/packages/momo-packages.yml
  title: ''
  type: Packages
  url: packages/momo-packages.yml
- group: build
  href: https://artifacts.apis.io/momo/packages/momo-packages.yml
  title: ''
  type: SDKs
  url: packages/momo-packages.yml
- group: auth
  href: https://artifacts.apis.io/momo/authentication/momo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/momo/scopes/momo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/momo-scopes.yml
- group: design
  href: https://artifacts.apis.io/momo/conventions/momo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momo-conventions.yml
- group: design
  href: https://artifacts.apis.io/momo/conventions/momo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/momo-conventions.yml
- group: design
  href: https://artifacts.apis.io/momo/errors/momo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/momo-error-codes.yml
- group: build
  href: https://artifacts.apis.io/momo/errors/momo-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/momo-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/momo/asyncapi/momo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/momo-webhooks.yml
- group: start
  href: https://artifacts.apis.io/momo/sandbox/momo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/momo-sandbox.yml
- group: build
  href: https://artifacts.apis.io/momo/cli/momo-cli.yml
  title: ''
  type: CLI
  url: cli/momo-cli.yml
- group: design
  href: https://artifacts.apis.io/momo/components/momo-components.yml
  title: ''
  type: Components
  url: components/momo-components.yml
- group: design
  href: https://artifacts.apis.io/momo/data-model/momo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/momo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/momo/changelog/momo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/momo-changelog.yml
- group: design
  href: https://artifacts.apis.io/momo/lifecycle/momo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/momo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/momo/conformance/momo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/momo/conformance/momo-conformance.yml
  title: ''
  type: Compliance
  url: conformance/momo-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/momo/plans/momo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/momo/rate-limits/momo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/momo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/momo/llms/momo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/momo/terms/momo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/momo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/momo/privacy/momo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/momo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/momo/eligibility/momo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/momo-eligibility.yml
created: '2026-08-26'
description: MoMo is Vietnam's largest mobile-money and e-wallet platform, operated by Online Mobile Services Joint Stock Company (Cong ty Co phan Dich vu Di dong Truc tuyen, "M_Service"), founded in 2007 and licensed by the State Bank of Vietnam for e-wallet, money transfer and collection/disbursement services. Alongside the consumer wallet it runs a merchant payments business whose public developer surface at developers.momo.vn documents the All-in-One (AIO v2) Payment Gateway for wallet, domestic ATM card, credit card, Apple Pay, Google Pay, Buy Now Pay Later, POS Quick Pay and static/dynamic QR acceptance, single and batch disbursement, collection links, and tokenised one-click and subscription payments. It also publishes a Business Page OpenAPI, a Voucher Distribution API and a Mini App Open Platform for third-party apps embedded inside the MoMo app. Integration is HMAC-SHA256 signed with RSA and AES payload encryption, uses requestId-based idempotency and server-to-server IPN callbacks,
  and is distributed as fourteen public Postman collections plus first-party PHP, Java and mobile SDKs.
finops:
- has_sources: true
  method: derived
  name: MoMo Finops
  primary_unit: ''
  service_category: ''
  slug: momo-finops
  template: true
image: https://homepage.momocdn.net/img/momo-amazone-s3-api-241029082636-638657871963540172.jpg
layout: provider
modified: '2026-08-26'
name: MoMo
nav: Providers
network: true
overview: 'MoMo is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including All-in-One Payment Gateway (AIO v2), and 3 more. Tagged areas include Payments, Mobile Payments, Fintech, Digital Wallet, and Payment Gateway.


  The MoMo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MoMo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
plans:
- name: MoMo Plans Pricing
  plan_count: 0
  slug: momo-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: MoMo Rate Limits
  slug: momo-rate-limits
scopes:
- name: MoMo Scopes
  scope_count: 6
  slug: momo-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 19.5
      score: 29.8
      weight: 0.15
    base: 48.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.43
  coverage:
    artifact_dirs: 32
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 83.7
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 50.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/momo/momo-2026-09-02T150621.png
security:
- kind: authentication
  name: MoMo Authentication
  slug: momo-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: MoMo Domain Security
  slug: momo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: momo
tags:
- Payments
- Mobile Payments
- Fintech
- Digital Wallet
- Payment Gateway
- QR Payments
- Disbursements
- Buy Now Pay Later
- E-Commerce
- Vietnam
website: https://www.momo.vn/
---
