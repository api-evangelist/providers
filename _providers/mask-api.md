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
api_count: 1
apis:
- description: Mask API is a powerful and flexible tool designed to help programmers and companies customize the response format of endpoint APIs, providing control over which fields are returned in API responses.
  name: Mask API
  slug: mask-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mask-api/plans/mask-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mask-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mask-api/rate-limits/mask-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mask-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mask-api/finops/mask-api-finops.yml
  title: ''
  type: FinOps
  url: finops/mask-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/mask-api/security/mask-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mask-api-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mask-API
- group: company
  title: ''
  type: Website
  url: https://maskapi.dev/
created: '2025-02-12'
description: Mask API is a powerful and flexible tool designed to help programmers and companies customize the response format of endpoint APIs, enabling selective field filtering and data transformation in API responses.
finops:
- has_sources: false
  method: generated
  name: Mask API Finops
  primary_unit: request
  service_category: API
  slug: mask-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mask-api.png
layout: provider
modified: '2026-04-28'
name: Mask API
nav: Providers
network: true
overview: Mask API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Tools, Developer Tools, and Response Filtering.
plans:
- name: Mask API Plans Pricing
  plan_count: 3
  slug: mask-api-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Mask API Rate Limits
  slug: mask-api-rate-limits
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mask-api/mask-api-2026-06-20T185015.png
security:
- kind: domain-security
  name: Mask API Domain Security
  slug: mask-api-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mask-api
tags:
- API Tools
- Developer Tools
- Response Filtering
website: https://maskapi.dev/
---
