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
api_count: 3
apis:
- description: Single-contract API providing access to consumer and business credit reports across major bureaus (Equifax, Experian, TransUnion). Supports soft and hard credit pulls, FICO and Vantage scoring models,
  name: CRS Credit Data API
  slug: credit-data-api
- description: API powering the eCredit Monitoring service for continuous consumer credit monitoring including alerts on credit profile changes.
  name: CRS Credit Monitoring API
  slug: credit-monitoring-api
- description: API for furnishing data to credit bureaus. Currently announced as coming soon on the CRS developer portal.
  name: CRS Data Furnishing API
  slug: data-furnishing-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/crs-credit-api/plans/crs-credit-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crs-credit-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crs-credit-api/rate-limits/crs-credit-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crs-credit-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crs-credit-api/finops/crs-credit-api-finops.yml
  title: ''
  type: FinOps
  url: finops/crs-credit-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/crs-credit-api/security/crs-credit-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crs-credit-api-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crscreditapi
- group: company
  title: ''
  type: Website
  url: https://crscreditapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crscreditapi.redoc.ly/
- group: docs
  title: ''
  type: Reference
  url: https://crscreditapi.redoc.ly/
- group: company
  title: ''
  type: Blog
  url: https://crscreditapi.com/blog/
created: '2024-11-14'
description: CRS Credit API delivers credit data-as-a-service for fast, compliant financial decisioning. The platform aggregates consumer and business credit, identity, fraud, and public records data from major bureaus (Equifax, Experian, TransUnion, LexisNexis, CIC, PitchPoint) through a single contract and developer interface.
finops:
- has_sources: false
  method: generated
  name: CRS Credit API Finops
  primary_unit: request
  service_category: API
  slug: crs-credit-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crs-credit-api.png
layout: provider
modified: '2026-04-28'
name: CRS Credit API
nav: Providers
network: true
overview: 'CRS Credit API is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Credit, Consumer Credit, Business Credit, Identity, and Fraud Prevention.


  CRS Credit API''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: CRS Credit API Plans Pricing
  plan_count: 3
  slug: crs-credit-api-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: CRS Credit API Rate Limits
  slug: crs-credit-api-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 7.1
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/crs-credit-api/crs-credit-api-2026-06-20T175259.png
security:
- kind: domain-security
  name: CRS Credit API Domain Security
  slug: crs-credit-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: crs-credit-api
tags:
- Credit
- Consumer Credit
- Business Credit
- Identity
- Fraud Prevention
- Data
website: https://crscreditapi.com/
---
