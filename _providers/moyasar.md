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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Moyasar Agentic Access
  operation_count: 27
  slug: moyasar-agentic-access
  summary_line: 27 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.moyasar.com/v1
  baseurl_source: declared
  description: Hosted invoices with a Moyasar-hosted checkout URL.
  name: Moyasar Invoices API
  slug: moyasar-invoices-api
- baseURL: https://api.moyasar.com/v1
  baseurl_source: declared
  description: Create and manage card and wallet payments.
  name: Moyasar Payments API
  slug: moyasar-payments-api
- baseURL: https://api.moyasar.com/v1
  baseurl_source: declared
  description: Payout accounts and payouts / disbursements.
  name: Moyasar Payouts API
  slug: moyasar-payouts-api
- baseURL: https://api.moyasar.com/v1
  baseurl_source: declared
  description: Client-side card tokenization using a publishable key.
  name: Moyasar Tokens API
  slug: moyasar-tokens-api
- baseURL: https://api.moyasar.com/v1
  baseurl_source: declared
  description: Server-to-server event notifications over HTTP POST.
  name: Moyasar Webhooks API
  slug: moyasar-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Moyasar Invoices API
  slug: open-moyasar-invoices-api
- collection_type: open
  name: Moyasar Invoices Payments API
  slug: open-moyasar-payments-api
- collection_type: open
  name: Moyasar Invoices Payouts API
  slug: open-moyasar-payouts-api
- collection_type: open
  name: Moyasar Invoices Tokens API
  slug: open-moyasar-tokens-api
- collection_type: open
  name: Moyasar Invoices Webhooks API
  slug: open-moyasar-webhooks-api
- collection_type: open
  name: Moyasar API
  slug: open-moyasar
common:
- group: other
  href: https://artifacts.apis.io/moyasar/capabilities/moyasar-capability-edges.yml
  title: Moyasar Business Capability Map
  type: CapabilityMap
  url: capabilities/moyasar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moyasar/agentic-access/moyasar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moyasar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moyasar/security/moyasar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moyasar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moyasar/authentication/moyasar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moyasar-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moyasar
- group: company
  title: ''
  type: Website
  url: https://moyasar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moyasar.com/
- group: commercial
  href: https://artifacts.apis.io/moyasar/plans/moyasar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moyasar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moyasar/rate-limits/moyasar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moyasar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moyasar/finops/moyasar-finops.yml
  title: ''
  type: FinOps
  url: finops/moyasar-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://moyasar.com/en/blog/
created: '2026-07-12'
description: Moyasar is a Saudi Arabian payment gateway that lets businesses accept online payments across mada, Visa, Mastercard, American Express, Apple Pay, Samsung Pay, and STC Pay. Its REST API (base https://api.moyasar.com/v1) covers payments (create, fetch, list, refund, capture, void), hosted invoices, card tokenization, webhooks, and payouts / disbursements. Authentication is HTTP Basic with a publishable or secret API key as the username and an empty password, in separate test and live modes.
finops:
- has_sources: true
  method: generated
  name: Moyasar Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: moyasar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moyasar.png
layout: provider
modified: '2026-07-12'
name: Moyasar
nav: Providers
network: true
overview: 'Moyasar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Invoices API, Payments API, Payouts API, and 2 more. Tagged areas include Payments, Payment Gateway, Saudi Arabia, MENA, and mada.


  The Moyasar catalog on APIs.io includes 1 Spectral governance ruleset.


  Moyasar''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Moyasar Plans Pricing
  plan_count: 2
  slug: moyasar-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Moyasar Rate Limits
  slug: moyasar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Moyasar API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: moyasar-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moyasar/moyasar-2026-08-07T184409.png
security:
- kind: authentication
  name: Moyasar Authentication
  slug: moyasar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Moyasar Domain Security
  slug: moyasar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moyasar
tags:
- Payments
- Payment Gateway
- Saudi Arabia
- MENA
- mada
- Cards
- Apple Pay
- STC Pay
- Invoices
- Fintech
website: https://moyasar.com/
---
