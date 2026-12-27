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
- description: The StepStone Group API provides access to platform services and data for enterprise integration and automation.
  name: StepStone Group API
  slug: stepstone-group-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/stepstone-group/plans/stepstone-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepstone-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stepstone-group/rate-limits/stepstone-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stepstone-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stepstone-group/finops/stepstone-group-finops.yml
  title: ''
  type: FinOps
  url: finops/stepstone-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/stepstone-group/security/stepstone-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepstone-group-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stepstone-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stepstone-group
- group: company
  title: ''
  type: Website
  url: https://www.stepstonegroup.com
- group: company
  title: ''
  type: Blog
  url: https://stepstonegroup.com/feed/
created: '2026-04-19'
description: StepStone Group is a major US corporation and Fortune 1000 company. The StepStone Group API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: StepStone Group Finops
  primary_unit: ''
  service_category: Private Markets / Investment Management
  slug: stepstone-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stepstone-group.png
layout: provider
modified: '2026-04-19'
name: StepStone Group
nav: Providers
network: true
overview: 'StepStone Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Private Markets, Investment, and Data.


  StepStone Group''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: StepStone Group Plans Pricing
  plan_count: 1
  slug: stepstone-group-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: StepStone Group Rate Limits
  slug: stepstone-group-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stepstone-group/stepstone-group-2026-06-20T194548.png
security:
- kind: domain-security
  name: StepStone Group Domain Security
  slug: stepstone-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stepstone-group
tags:
- Private Markets
- Investment
- Data
website: https://www.stepstonegroup.com
---
