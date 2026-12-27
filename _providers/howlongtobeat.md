---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Community-accessible interface to HowLongToBeat game completion time data. Provides search-by-game-name and game-detail lookups returning main story, main story plus extras, completionist, and all-sty
  name: HowLongToBeat API
  slug: howlongtobeat-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/howlongtobeat/security/howlongtobeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howlongtobeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://howlongtobeat.com
- group: docs
  title: ''
  type: Documentation
  url: https://howlongtobeat.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/howlongtobeat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ign-entertainment
- group: company
  title: ''
  type: Blog
  url: https://howlongtobeat.com
- group: commercial
  title: ''
  type: Pricing
  url: https://howlongtobeat.com
- group: operate
  title: ''
  type: StatusPage
  url: https://howlongtobeat.com
- group: other
  title: ''
  type: X
  url: https://x.com/HowLongToBeat
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/howlongtobeat/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/howlongtobeat/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/howlongtobeat/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: HowLongToBeat is a game completion time database that tracks how long it takes to finish thousands of video games. Community-sourced data provides average completion times across multiple play styles including main story, main story plus extras, completionist, and all styles. The site is owned by IGN Entertainment (Ziff Davis) and does not publish an official public API; all programmatic access relies on community-built wrappers that query the website directly.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/howlongtobeat.png
layout: provider
modified: '2026-06-13'
name: HowLongToBeat
nav: Providers
network: true
overview: 'HowLongToBeat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Games, Video Games, Game Completion Times, Game Database, and Community Data.


  HowLongToBeat''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 5
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/howlongtobeat/howlongtobeat-2026-06-20T182851.png
security:
- kind: domain-security
  name: HowLongToBeat Domain Security
  slug: howlongtobeat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: howlongtobeat
tags:
- Games
- Video Games
- Game Completion Times
- Game Database
- Community Data
website: https://howlongtobeat.com
---
