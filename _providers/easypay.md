---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the EasyPay/Fawaterak payment gateway. Authenticated with a vendor Bearer token, it lists available payment methods, creates invoice and payment links, initiates payment on an invoice, an
  name: Fawaterak API v2
  slug: fawaterak-api-v2
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://fawaterk.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.fawaterk.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://app.fawaterk.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://app.fawaterk.com/documentation
- group: start
  title: ''
  type: SignUp
  url: https://fawaterk.com/join-us/
- group: start
  title: ''
  type: Login
  url: https://app.fawaterk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fawaterk.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fawaterk.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fawaterk.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://fawaterk.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://fawaterk.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/easypay/authentication/easypay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easypay-authentication.yml
- group: design
  href: https://artifacts.apis.io/easypay/conventions/easypay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easypay-conventions.yml
- group: design
  href: https://artifacts.apis.io/easypay/errors/easypay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easypay-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/easypay/rate-limits/easypay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easypay-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/easypay/lifecycle/easypay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easypay-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/easypay/security/easypay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easypay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/easypay/well-known/easypay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easypay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/easypay/mcp/easypay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/easypay-mcp.yml
created: '2026-07-17'
description: EasyPay (Fawaterak) is an Egyptian digital payment gateway that lets businesses accept online payments and send invoices and payment links over WhatsApp or SMS without needing a website. It supports Visa, MasterCard, Meeza, Fawry, mobile wallets, and cash collection, and serves more than 20,000 businesses across retail and e-commerce, healthcare, education, real estate, logistics, and hospitality. The Fawaterak REST API (base https://app.fawaterk.com/api/v2/) is authenticated with a vendor Bearer token and exposes operations to list payment methods, create invoice/payment links, initiate payment on an invoice, and retrieve invoice data, with rate limiting signalled via X-RateLimit-* response headers.
image: https://fawaterk.com/wp-content/uploads/2023/01/fawaterak-logo.png
layout: provider
modified: '2026-07-18'
name: EasyPay
nav: Providers
network: true
overview: 'EasyPay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Gateway, Invoicing, and Fintech.


  EasyPay''s developer surface includes documentation, API reference, signup flow, pricing, engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: EasyPay Rate Limits
  slug: easypay-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 23.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 22.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/easypay/easypay-2026-07-25T212717.png
security:
- kind: authentication
  name: EasyPay Authentication
  slug: easypay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EasyPay Domain Security
  slug: easypay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easypay
tags:
- Company
- Payments
- Payment Gateway
- Invoicing
- Fintech
- E-Commerce
- Egypt
- Online Payments
website: https://fawaterk.com
---
