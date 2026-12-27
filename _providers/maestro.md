---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/maestro/plans/maestro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maestro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maestro/rate-limits/maestro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maestro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maestro/finops/maestro-finops.yml
  title: ''
  type: FinOps
  url: finops/maestro-finops.yml
- group: auth
  href: https://artifacts.apis.io/maestro/security/maestro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maestro-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maestro-pms
- group: other
  title: ''
  type: ProductPage
  url: https://maestropms.com
created: '2025-02-21'
description: Maestro PMS is an all-in-one property management software solution serving independent hotels, resorts, and multi-property groups. The platform advertises open APIs that support more than 800 third-party integrations, but does not publish public OpenAPI documentation; integrations are arranged through the partner program.
finops:
- has_sources: false
  method: generated
  name: Maestro PMS Finops
  primary_unit: request
  service_category: API
  slug: maestro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maestro.png
layout: provider
modified: '2026-07-25'
name: Maestro PMS
nav: Providers
network: true
overview: Maestro PMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Hospitality, Hotels, PMS, and Resorts.
plans:
- name: Maestro PMS Plans Pricing
  plan_count: 3
  slug: maestro-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Maestro PMS Rate Limits
  slug: maestro-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.97
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maestro/maestro-2026-06-20T184834.png
security:
- kind: domain-security
  name: Maestro PMS Domain Security
  slug: maestro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maestro
tags:
- Property Management
- Hospitality
- Hotels
- PMS
- Resorts
---
