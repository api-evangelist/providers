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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bridgestone.com/corporate/news/
- group: auth
  href: https://artifacts.apis.io/bridgestone/security/bridgestone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgestone-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bridgestone
- group: company
  title: ''
  type: Website
  url: https://www.bridgestone.com/
- group: commercial
  href: https://artifacts.apis.io/bridgestone/plans/bridgestone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bridgestone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bridgestone/rate-limits/bridgestone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bridgestone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bridgestone/finops/bridgestone-finops.yml
  title: ''
  type: FinOps
  url: finops/bridgestone-finops.yml
created: '2026-05-06'
description: Bridgestone Corporation is a Japanese global tire and rubber manufacturer headquartered in Tokyo. Bridgestone produces tires for passenger, commercial, off-road, and aircraft applications, plus diversified rubber and chemical products, and is one of the largest tire makers in the world.
finops:
- has_sources: true
  method: generated
  name: Bridgestone Finops
  primary_unit: ''
  service_category: Industrial / Tires
  slug: bridgestone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bridgestone.png
layout: provider
modified: '2026-10-06'
name: Bridgestone
nav: Providers
network: true
overview: 'Bridgestone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tires, Rubber, Automotive, and OEM Supplier.


  Bridgestone''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Bridgestone Plans Pricing
  plan_count: 1
  slug: bridgestone-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Bridgestone Rate Limits
  slug: bridgestone-rate-limits
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 26.0
    catalog_earned_first_party: 0.0
    catalog_gap: 89.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bridgestone/bridgestone-2026-06-20T173655.png
security:
- kind: domain-security
  name: Bridgestone Domain Security
  slug: bridgestone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bridgestone
tags:
- Tires
- Rubber
- Automotive
- OEM Supplier
website: https://www.bridgestone.com/
---
