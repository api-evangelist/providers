---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/federal-bureau-of-prisons/plans/federal-bureau-of-prisons-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federal-bureau-of-prisons-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/federal-bureau-of-prisons/rate-limits/federal-bureau-of-prisons-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-bureau-of-prisons-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-bureau-of-prisons/finops/federal-bureau-of-prisons-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-bureau-of-prisons-finops.yml
- group: auth
  href: https://artifacts.apis.io/federal-bureau-of-prisons/security/federal-bureau-of-prisons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-bureau-of-prisons-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/officialfbop
- group: company
  title: ''
  type: Website
  url: https://www.bop.gov
- group: company
  title: ''
  type: Careers
  url: https://www.bop.gov/jobs/
created: '2024-11-30'
description: The Federal Bureau of Prisons (BOP) is responsible for the custody and care of federal inmates in the United States. The BOP operates the inmate locator and publishes facility information online but does not currently offer a public, documented developer API.
finops:
- has_sources: false
  method: generated
  name: Federal Bureau of Prisons Finops
  primary_unit: request
  service_category: API
  slug: federal-bureau-of-prisons-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-bureau-of-prisons.png
layout: provider
modified: '2026-07-25'
name: Federal Bureau of Prisons
nav: Providers
network: true
overview: Federal Bureau of Prisons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Corrections, Federal Government, and Prisons.
plans:
- name: Federal Bureau of Prisons Plans Pricing
  plan_count: 3
  slug: federal-bureau-of-prisons-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Federal Bureau of Prisons Rate Limits
  slug: federal-bureau-of-prisons-rate-limits
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 6.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/federal-bureau-of-prisons/federal-bureau-of-prisons-2026-06-20T181111.png
security:
- kind: domain-security
  name: Federal Bureau of Prisons Domain Security
  slug: federal-bureau-of-prisons-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: federal-bureau-of-prisons
tags:
- Corrections
- Federal Government
- Prisons
website: https://www.bop.gov
---
