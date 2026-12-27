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
- description: The central API hub for Developers, Consumers, Application Managers, and Architects to discover and use P&G APIs.
  name: P&G Developer API Marketplace
  slug: p-g
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/p-g/plans/p-g-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/p-g-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/p-g/rate-limits/p-g-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/p-g-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/p-g/finops/p-g-finops.yml
  title: ''
  type: FinOps
  url: finops/p-g-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://us.pg.com/blogs/
- group: auth
  href: https://artifacts.apis.io/p-g/security/p-g-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/p-g-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/p-g/security/p-g-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/p-g-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/procter-gamble
- group: start
  title: ''
  type: Portal
  url: https://developer.pg.com/
- group: company
  title: ''
  type: Website
  url: https://www.pg.com/
created: '2025-02-08'
description: Procter & Gamble provides an API Marketplace - the central API hub for Developers, Consumers, Application Managers, and Architects to discover and use P&G APIs.
finops:
- has_sources: false
  method: generated
  name: P&G Finops
  primary_unit: request
  service_category: API
  slug: p-g-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/p-g.png
layout: provider
modified: '2026-10-06'
name: P&G
nav: Providers
network: true
overview: 'P&G is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Marketplace and Consumer Goods.


  P&G''s developer surface includes engineering blog, developer portal, and 7 more developer resources.'
plans:
- name: P&G Plans Pricing
  plan_count: 3
  slug: p-g-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: P&G Rate Limits
  slug: p-g-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.04
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 21.4
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/p-g/p-g-2026-06-20T191300.png
security:
- kind: domain-security
  name: P&G Domain Security
  slug: p-g-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: P&G Vulnerability Disclosure
  slug: p-g-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: p-g
tags:
- API Marketplace
- Consumer Goods
website: https://www.pg.com/
---
