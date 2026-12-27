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
  href: https://artifacts.apis.io/huuva/security/huuva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huuva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huuva.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huuva.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/huuva/privacy/huuva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/huuva-privacy-policy.yml
created: '2026-07-17'
description: Huuva is a Finnish food-court aggregator that lets customers order from multiple partner restaurants in a single order under the tagline "The hottest restaurants, all in one address." It operates physical food-court locations across Finland and runs a consumer web and mobile ordering platform for delivery and pickup, alongside lunch services and gift cards. Huuva is a consumer marketplace in the restaurant-technology and food-delivery space and does not currently publish a public developer or API program. It is a General Catalyst portfolio company based in Europe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/huuva.png
layout: provider
modified: '2026-07-19'
name: Huuva
nav: Providers
network: true
overview: Huuva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Restaurant Technology, Food Court, and Marketplace.
random_paper: 33
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huuva/huuva-2026-07-25T221752.png
security:
- kind: domain-security
  name: Huuva Domain Security
  slug: huuva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: huuva
tags:
- Company
- Food Delivery
- Restaurant Technology
- Food Court
- Marketplace
- Consumer
- Finland
- Ordering Platform
- Restaurant
website: https://huuva.io
---
