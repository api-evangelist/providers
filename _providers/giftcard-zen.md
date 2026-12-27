---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/giftcard-zen/security/giftcard-zen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giftcard-zen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giftcardzen.com
created: '2026-07-17'
description: Giftcard Zen was a secondary gift-card marketplace founded in 2012 by Aaron Dragushan in Phoenix, Arizona, that let consumers sell unwanted gift cards for cash and buy discounted gift cards from retailers such as Target, Home Depot, Lowe's, Walmart and Best Buy. Backed by 500 Global, the company was acquired by RetailMeNot in April 2016 for roughly $22 million in cash (plus an earnout) and folded into RetailMeNot's digital savings platform. The giftcardzen.com domain no longer operates as an independent service and redirects to RetailMeNot; the company exposes no public developer or API surface. This profile is retained for network provenance.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/giftcard-zen.png
layout: provider
modified: '2026-07-20'
name: Giftcard Zen
nav: Providers
network: true
overview: Giftcard Zen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gift Cards, Marketplace, Secondary Market, and E-Commerce.
random_paper: 14
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.73
      facet: regulatory
      mean: 19.5
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Giftcard Zen Domain Security
  slug: giftcard-zen-domain-security
  summary_line: no transport/DNS hardening detected
slug: giftcard-zen
tags:
- Company
- Gift Cards
- Marketplace
- Secondary Market
- E-Commerce
- Retail
- Payments
- Acquired
website: https://giftcardzen.com
---
