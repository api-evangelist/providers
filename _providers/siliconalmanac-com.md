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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/siliconalmanac-com/plans/siliconalmanac-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siliconalmanac-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/siliconalmanac-com/hosts/siliconalmanac-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siliconalmanac-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://desk.siliconalmanac.com/pricing.php
- group: company
  title: ''
  type: Newsroom
  url: https://siliconalmanac.com/browse/news/
- group: auth
  href: https://artifacts.apis.io/siliconalmanac-com/security/siliconalmanac-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siliconalmanac-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siliconalmanac.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://siliconalmanac.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Silicon Almanac provides a comprehensive, searchable database of semiconductor industry companies, earnings, filings, and value chain data. It aggregates public SEC filings, company reports, and market data to enable analysis of chip manufacturers, fabs, and related financial metrics. The platform is published by YINDOR and offers tools for AI assistants via its MCP endpoint.
layout: provider
modified: '2026-11-24'
name: Silicon Almanac
nav: Providers
network: true
overview: 'Silicon Almanac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Data, Analytics, Artificial Intelligence, and Market Research.


  Silicon Almanac''s developer surface includes pricing and 5 more developer resources.'
plans:
- name: Silicon Almanac Plans Pricing
  plan_count: 3
  slug: siliconalmanac-com-plans-pricing
random_paper: 34
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silicon Almanac Domain Security
  slug: siliconalmanac-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: siliconalmanac-com
tags:
- Semiconductors
- Data
- Analytics
- Artificial Intelligence
- Market Research
website: https://siliconalmanac.com/
---
