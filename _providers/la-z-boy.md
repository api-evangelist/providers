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
api_count: 1
apis:
- description: The La-Z-Boy API provides access to platform services and data for enterprise integration and automation.
  name: La-Z-Boy API
  slug: la-z-boy-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/la-z-boy/plans/la-z-boy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/la-z-boy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/la-z-boy/rate-limits/la-z-boy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/la-z-boy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/la-z-boy/finops/la-z-boy-finops.yml
  title: ''
  type: FinOps
  url: finops/la-z-boy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.la-z-boy.com/blog/
- group: auth
  href: https://artifacts.apis.io/la-z-boy/security/la-z-boy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-z-boy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/la-z-boy
- group: company
  title: ''
  type: Website
  url: https://www.la-z-boy.com
created: '2026-04-19'
description: La-Z-Boy is a major US corporation and Fortune 1000 company. The La-Z-Boy API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: La-Z-Boy Finops
  primary_unit: ''
  service_category: Retail / Furniture
  slug: la-z-boy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/la-z-boy.png
layout: provider
modified: '2026-10-06'
name: La-Z-Boy
nav: Providers
network: true
overview: 'La-Z-Boy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Furniture, Home Products, and Retail.


  La-Z-Boy''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: La-Z-Boy Plans Pricing
  plan_count: 1
  slug: la-z-boy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: La-Z-Boy Rate Limits
  slug: la-z-boy-rate-limits
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.7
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
screenshot: https://apis.io/screenshots/la-z-boy/la-z-boy-2026-06-20T184234.png
security:
- kind: domain-security
  name: La-Z-Boy Domain Security
  slug: la-z-boy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: la-z-boy
tags:
- Furniture
- Home Products
- Retail
website: https://www.la-z-boy.com
---
