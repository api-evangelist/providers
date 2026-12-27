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
- description: Hobart's API integration helps automate the work order workflow process and streamline the exchange of data between partner systems and Hobart's service operations. Implementation requires the Web Ser
  name: Hobart Work Order Web Service
  slug: work-order-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hobart/plans/hobart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hobart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hobart/rate-limits/hobart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hobart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hobart/finops/hobart-finops.yml
  title: ''
  type: FinOps
  url: finops/hobart-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.hobartcorp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.hobartcorp.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/hobart/security/hobart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hobart-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hobart
- group: company
  title: ''
  type: Website
  url: https://www.hobartcorp.com
created: '2024-01-15'
description: Hobart is a leading commercial food service equipment manufacturer that offers an API integration to automate work order workflow and streamline the exchange of data between partner systems and Hobart service operations.
finops:
- has_sources: false
  method: generated
  name: Hobart Finops
  primary_unit: request
  service_category: API
  slug: hobart-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hobart.png
layout: provider
modified: '2026-10-06'
name: Hobart
nav: Providers
network: true
overview: 'Hobart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Equipment, Food Service, Work Orders, and Services.


  Hobart''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Hobart Plans Pricing
  plan_count: 3
  slug: hobart-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Hobart Rate Limits
  slug: hobart-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hobart/hobart-2026-06-20T182807.png
security:
- kind: domain-security
  name: Hobart Domain Security
  slug: hobart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hobart
tags:
- Equipment
- Food Service
- Work Orders
- Services
website: https://www.hobartcorp.com
---
