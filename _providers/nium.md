---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Cross-border payouts to bank accounts, cards and wallets in 220+ countries with real-time delivery in 100+.
  name: Nium Payout API
  slug: nium-payout-api
- description: Accept payments via bank transfers, cards and wallets across 35+ countries.
  name: Nium Payin API
  slug: nium-payin-api
- description: Multi-currency virtual wallets for storing and managing funds.
  name: Nium Wallet API
  slug: nium-wallet-api
- description: Issue and manage virtual and physical cards.
  name: Nium Cards API
  slug: nium-cards-api
- description: Real-time foreign exchange quotes and conversions.
  name: Nium FX API
  slug: nium-fx-api
- description: KYC/KYB onboarding flows for individuals and corporates.
  name: Nium Onboarding API
  slug: nium-onboarding-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/nium/plans/nium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nium/rate-limits/nium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nium/finops/nium-finops.yml
  title: ''
  type: FinOps
  url: finops/nium-finops.yml
- group: company
  title: ''
  type: Website
  url: https://nium.com
- group: auth
  href: https://artifacts.apis.io/nium/security/nium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nium-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nium.com/blog
created: '2026-05-08'
description: Nium is a global payments infrastructure platform for cross-border payouts, collections, FX, and card issuing. Serves financial institutions, fintechs, and corporates with a single API.
finops:
- has_sources: true
  method: generated
  name: Nium Finops
  primary_unit: ''
  service_category: Fintech
  slug: nium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nium.png
layout: provider
modified: '2026-09-16'
name: Nium
nav: Providers
network: true
overview: 'Nium is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Cross-Border, Payments, Foreign Exchange, and Issuing.


  Nium''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Nium Plans Pricing
  plan_count: 1
  slug: nium-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Nium Rate Limits
  slug: nium-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nium/nium-2026-06-20T190335.png
security:
- kind: domain-security
  name: Nium Domain Security
  slug: nium-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nium
tags:
- Fintech
- Cross-Border
- Payments
- Foreign Exchange
- Issuing
- Cross-Border Payments
website: https://nium.com
---
