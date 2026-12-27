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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Domo API allows users to integrate and interact with data from various sources within the Domo platform. With Domo API, users can access real-time data, automate data processes, and create custom data
  name: Domo API
  slug: domo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/domo/plans/domo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/domo/rate-limits/domo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/domo/finops/domo-finops.yml
  title: ''
  type: FinOps
  url: finops/domo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.domo.com/blog
- group: auth
  href: https://artifacts.apis.io/domo/security/domo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domo-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/domoinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/domo-inc
- group: company
  title: ''
  type: Website
  url: https://www.domo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.domo.com
created: '2025-03-01'
description: Domo is a cloud-based software company that specializes in providing business intelligence tools for organizations. Their platform allows businesses to gather, analyze, and visualize data from various sources in order to make more informed decisions. Domo helps companies streamline their data management processes and gain valuable insights into their operations, sales, marketing, and overall performance.
finops:
- has_sources: false
  method: generated
  name: Domo Finops
  primary_unit: request
  service_category: API
  slug: domo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/domo.png
layout: provider
modified: '2026-10-06'
name: Domo
nav: Providers
network: true
overview: 'Domo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analysis, Business Intelligence, Data, Pipelines, and Visualization.


  Domo''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Domo Plans Pricing
  plan_count: 3
  slug: domo-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Domo Rate Limits
  slug: domo-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/domo/domo-2026-06-20T180144.png
security:
- kind: domain-security
  name: Domo Domain Security
  slug: domo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: domo
tags:
- Analysis
- Business Intelligence
- Data
- Pipelines
- Visualization
website: https://www.domo.com
---
