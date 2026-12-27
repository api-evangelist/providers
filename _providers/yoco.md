---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Yoco Agentic Access
  operation_count: 10
  slug: yoco-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 5
apis:
- baseURL: https://payments.yoco.com/api
  baseurl_source: declared
  description: Create and manage hosted checkout sessions.
  name: Yoco Checkout API
  slug: yoco-checkout-api
- baseURL: https://payments.yoco.com/api
  baseurl_source: declared
  description: Read shareable payment links (versioned Yoco API).
  name: Yoco Payment Links API
  slug: yoco-payment-links-api
- baseURL: https://payments.yoco.com/api
  baseurl_source: declared
  description: Read payment records (versioned Yoco API).
  name: Yoco Payments API
  slug: yoco-payments-api
- baseURL: https://payments.yoco.com/api
  baseurl_source: declared
  description: Refund completed checkouts and read refund records.
  name: Yoco Refunds API
  slug: yoco-refunds-api
- baseURL: https://payments.yoco.com/api
  baseurl_source: declared
  description: Register and manage webhook endpoints for event notifications.
  name: Yoco Webhooks API
  slug: yoco-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Yoco Online Payments Checkout API
  slug: open-yoco-checkout-api
- collection_type: open
  name: Yoco Online Payments Checkout Payment Links API
  slug: open-yoco-payment-links-api
- collection_type: open
  name: Yoco Online Checkout Payments API
  slug: open-yoco-payments-api
- collection_type: open
  name: Yoco Online Payments Checkout Refunds API
  slug: open-yoco-refunds-api
- collection_type: open
  name: Yoco Online Payments Checkout Webhooks API
  slug: open-yoco-webhooks-api
- collection_type: open
  name: Yoco Online Payments API
  slug: open-yoco
common:
- group: company
  title: ''
  type: Blog
  url: https://www.yoco.com/za/blog/
- group: agent
  href: https://artifacts.apis.io/yoco/agentic-access/yoco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yoco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yoco/security/yoco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yoco/authentication/yoco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yoco-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yoco
- group: company
  title: ''
  type: Website
  url: https://www.yoco.com/za/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yoco.com
- group: commercial
  href: https://artifacts.apis.io/yoco/plans/yoco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yoco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yoco/rate-limits/yoco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yoco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yoco/finops/yoco-finops.yml
  title: ''
  type: FinOps
  url: finops/yoco-finops.yml
created: '2026-07-12'
description: Yoco is a South African fintech providing card acceptance and payments infrastructure for small and medium businesses - card machines, point of sale, and online payments. Its developer platform exposes REST APIs for accepting online card payments - the Checkout API (server-side hosted checkout at payments.yoco.com/api) for creating payment sessions and issuing refunds, plus a newer versioned Yoco API (api.yoco.com/v1) for reading payments, refunds, and payment links. Integrations authenticate with a secret key (Bearer) and receive asynchronous notifications via signed webhooks. Yoco operates primarily in South Africa and settles in ZAR.
finops:
- has_sources: true
  method: generated
  name: Yoco Finops
  primary_unit: ''
  service_category: Payments and Financial Infrastructure
  slug: yoco-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yoco.png
layout: provider
modified: '2026-10-06'
name: Yoco
nav: Providers
network: true
overview: 'Yoco is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Checkout API, Payment Links API, Payments API, and 2 more. Tagged areas include Payments, Fintech, Payment Gateway, Card Payments, and South Africa.


  The Yoco catalog on APIs.io includes 1 Spectral governance ruleset.


  Yoco''s developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Yoco Plans Pricing
  plan_count: 3
  slug: yoco-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Yoco Rate Limits
  slug: yoco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Yoco API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 2
  slug: yoco-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 17.0
    developer_ergonomics: 31.4
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 19.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yoco/yoco-2026-09-02T171307.png
security:
- kind: authentication
  name: Yoco Authentication
  slug: yoco-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Yoco Domain Security
  slug: yoco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yoco
tags:
- Payments
- Fintech
- Payment Gateway
- Card Payments
- South Africa
- Online Payments
- Checkout
- Point-of-Sale
- Small Business
- Financial Infrastructure
website: https://www.yoco.com/za/
---
