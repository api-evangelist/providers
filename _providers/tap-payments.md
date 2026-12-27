---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Tap Payments Agentic Access
  operation_count: 29
  slug: tap-payments-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 1
apis:
- description: Server-to-server HTTP POST callbacks (Instant Payment Notification) that Tap sends to your configured endpoint when a charge, authorize, invoice, or recurring payment changes state. Payloads are signe
  name: Tap Payments Webhooks
  slug: tap-payments-webhooks
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Authorize (hold) funds for later capture.
  name: Tap Payments Authorize API
  slug: tap-payments-authorize-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Business, merchant, and destination onboarding.
  name: Tap Payments Business API
  slug: tap-payments-business-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Saved cards (card-on-file) attached to a customer.
  name: Tap Payments Cards API
  slug: tap-payments-cards-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Charge a card or other payment source.
  name: Tap Payments Charges API
  slug: tap-payments-charges-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Customer records for vaulting and recurring payments.
  name: Tap Payments Customers API
  slug: tap-payments-customers-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Hosted, payable invoices.
  name: Tap Payments Invoices API
  slug: tap-payments-invoices-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Settlements paid out to the merchant.
  name: Tap Payments Payouts API
  slug: tap-payments-payouts-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Refund a captured charge.
  name: Tap Payments Refunds API
  slug: tap-payments-refunds-api
- baseURL: https://api.tap.company/v2
  baseurl_source: declared
  description: Single-use tokenization of cards and wallets.
  name: Tap Payments Tokens API
  slug: tap-payments-tokens-api
artifact_total: 27
collections:
- collection_type: open
  name: Tap Payments Authorize API
  slug: open-tap-payments-authorize-api
- collection_type: open
  name: Tap Payments Authorize Business API
  slug: open-tap-payments-business-api
- collection_type: open
  name: Tap Payments Authorize Cards API
  slug: open-tap-payments-cards-api
- collection_type: open
  name: Tap Payments Authorize Charges API
  slug: open-tap-payments-charges-api
- collection_type: open
  name: Tap Payments Authorize Customers API
  slug: open-tap-payments-customers-api
- collection_type: open
  name: Tap Payments Authorize Invoices API
  slug: open-tap-payments-invoices-api
- collection_type: open
  name: Tap Payments Authorize Payouts API
  slug: open-tap-payments-payouts-api
- collection_type: open
  name: Tap Payments Authorize Refunds API
  slug: open-tap-payments-refunds-api
- collection_type: open
  name: Tap Payments Authorize Tokens API
  slug: open-tap-payments-tokens-api
- collection_type: open
  name: Tap Payments API
  slug: open-tap-payments
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.tap.company/rss/
- group: other
  href: https://artifacts.apis.io/tap-payments/capabilities/tap-payments-capability-edges.yml
  title: Tap Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/tap-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tap-payments/agentic-access/tap-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tap-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tap-payments/security/tap-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tap-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tap-payments/authentication/tap-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tap-payments-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tap-Payments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tap-payments
- group: company
  title: ''
  type: Website
  url: https://www.tap.company
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tap.company/docs/get-started
- group: commercial
  href: https://artifacts.apis.io/tap-payments/plans/tap-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tap-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tap-payments/rate-limits/tap-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tap-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tap-payments/finops/tap-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/tap-payments-finops.yml
created: '2026-07-12'
description: Tap Payments is a payment gateway and financial infrastructure provider for the Middle East and North Africa (MENA). Its REST API lets merchants accept online payments across the GCC and Egypt - cards (Visa, Mastercard, Amex), local schemes (mada in Saudi Arabia, KNET in Kuwait, Benefit in Bahrain), and wallets (Apple Pay, Google Pay) - through Charges and Authorize/Capture flows, with Tokens for saved cards, Customers, Refunds, Invoices, Payouts, and merchant onboarding via the Business API. Authentication is a secret API key passed as a Bearer token, with separate test and live keys issued from the Tap dashboard.
finops:
- has_sources: true
  method: generated
  name: Tap Payments Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: tap-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tap-payments.png
layout: provider
modified: '2026-10-06'
name: Tap Payments
nav: Providers
network: true
overview: 'Tap Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authorize API, Business API, Cards API, and 7 more. Tagged areas include Payments, Fintech, Payment Gateway, MENA, and Middle East.


  The Tap Payments catalog on APIs.io includes 1 Spectral governance ruleset.


  Tap Payments'' developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Tap Payments Plans Pricing
  plan_count: 3
  slug: tap-payments-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Tap Payments Rate Limits
  slug: tap-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Tap Payments API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: tap-payments-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.3
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tap-payments/tap-payments-2026-09-02T162529.png
security:
- kind: authentication
  name: Tap Payments Authentication
  slug: tap-payments-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tap Payments Domain Security
  slug: tap-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tap-payments
tags:
- Payments
- Fintech
- Payment Gateway
- MENA
- Middle East
- Online Payments
- Charges
- Cards
- KNET
- mada
- Financial Infrastructure
website: https://www.tap.company
---
