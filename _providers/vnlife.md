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
    agent_skills: false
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
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The VNPAY-QR payment gateway (vpcpay) processes card, QR, ATM/bank-account and international-card payments via a browser redirect plus server-to-server IPN callback. Requests carry vnp_ parameters sig
  name: VNPAY Payment Gateway
  slug: vnpay-payment-gateway
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vnlife/security/vnlife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vnlife-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sandbox.vnpayment.vn/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://sandbox.vnpayment.vn/apis/docs/gioi-thieu/gioi-thieu.html
- group: docs
  title: ''
  type: APIReference
  url: https://sandbox.vnpayment.vn/apis/docs/thanh-toan-pay/pay.html
- group: company
  title: ''
  type: Website
  url: https://vnpay.vn
- group: operate
  title: ''
  type: Support
  url: https://vnpay.vn/lien-he
- group: company
  title: ''
  type: Blog
  url: https://vnpay.vn/tin-tuc
- group: start
  title: ''
  type: GettingStarted
  url: https://sandbox.vnpayment.vn/apis/docs/huong-dan-tich-hop/
- group: start
  href: https://artifacts.apis.io/vnlife/sandbox/vnlife-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vnlife-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/vnlife/authentication/vnlife-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vnlife-authentication.yml
- group: design
  href: https://artifacts.apis.io/vnlife/conventions/vnlife-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vnlife-conventions.yml
- group: design
  href: https://artifacts.apis.io/vnlife/conventions/vnlife-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vnlife-conventions.yml
- group: design
  href: https://artifacts.apis.io/vnlife/errors/vnlife-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vnlife-problem-types.yml
- group: build
  href: https://artifacts.apis.io/vnlife/errors/vnlife-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/vnlife-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/vnlife/lifecycle/vnlife-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vnlife-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vnlife/conformance/vnlife-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vnlife-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sandbox.vnpayment.vn/apis/
- group: operate
  href: https://artifacts.apis.io/vnlife/changelog/vnlife-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vnlife-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vnlife/mcp/vnlife-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vnlife-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vnlife/llms/vnlife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vnlife-llms.txt
created: '2026-07-17'
description: VNLIFE is the Vietnamese technology and financial-services holding group whose flagship business is VNPAY (Vietnam Payment Solution Joint Stock Company), the leading electronic-payment provider in Vietnam. VNLIFE operates a payments and lifestyle ecosystem spanning the VNPAY-QR payment gateway (integrated across 40+ banks and 15+ e-wallets), SmartPOS/PhonePOS acceptance hardware, the VNPAY super-app, VnShop e-commerce, taxi booking, e-invoicing, and B2B payment platforms serving 350,000+ merchants, 450,000+ acceptance points, and 60M+ users. The VNPAY payment gateway is exposed as a documented redirect/IPN HTTP API (VNPAY-QR / vpcpay) secured with HMAC-SHA512 checksums. VNLIFE is backed by investors including SoftBank Vision Fund and GIC.
image: https://vnpay.vn/assets/images/logo-vnpay-qr.png
layout: provider
modified: '2026-07-21'
name: VNLIFE
nav: Providers
network: true
overview: 'VNLIFE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Payment Gateway, and QR Payments.


  VNLIFE''s developer surface includes documentation, API reference, support, engineering blog, getting-started guide, sandbox, authentication, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 21.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vnlife/vnlife-2026-09-02T170159.png
security:
- kind: authentication
  name: VNLIFE Authentication
  slug: vnlife-authentication
  summary_line: checksum-signature/merchant-credential · 2 schemes
- kind: domain-security
  name: VNLIFE Domain Security
  slug: vnlife-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vnlife
tags:
- Company
- Fintech
- Payments
- Payment Gateway
- QR Payments
- E-Commerce
- Vietnam
- Financial Services
website: https://vnpay.vn
---
