---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides analytics and yield forecasting for farmers.
  name: Bountiful API
  slug: bountiful-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bountiful/vendors/bountiful-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bountiful-vendors.yml
- group: other
  href: https://artifacts.apis.io/bountiful/hosts/bountiful-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bountiful-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bountiful.ag/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://blog.bountiful.ag/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bountiful.ag/
- group: auth
  href: https://artifacts.apis.io/bountiful/security/bountiful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bountiful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bountiful.ag/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.bountiful.ag/mcp
  - status: 403
    url: https://blog.bountiful.ag/mcp
  - status: 200
    url: https://bountiful.ag/
  reason: partner-login
  state: gated
created: '2026-12-11'
description: Bountiful provides transparent analytics and yield forecasting for farmers and the broader agricultural industry. Their platform offers actionable insights, predictive models, and data-driven recommendations to help growers optimize crop yields, reduce waste, and improve sustainability across the supply chain.
image: https://bountiful.ag/wp-content/themes/bountiful/assets/images/favicon.png
layout: provider
modified: '2026-12-11'
name: Bountiful
nav: Providers
network: true
overview: 'Bountiful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Analytics, Forecasting, and Software-as-a-Service.


  Bountiful''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bountiful Domain Security
  slug: bountiful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bountiful
tags:
- Company
- Agriculture
- Analytics
- Forecasting
- Software-as-a-Service
- Yield
website: https://bountiful.ag/
---
