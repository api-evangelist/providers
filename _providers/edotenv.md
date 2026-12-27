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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/edotenv/hosts/edotenv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edotenv-hosts.yml
- group: other
  href: https://artifacts.apis.io/edotenv/vendors/edotenv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edotenv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edotenv/security/edotenv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edotenv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edotenv.com
- group: other
  title: ''
  type: Leadership
  url: https://edotenv.com/?tab=team
- group: company
  title: ''
  type: Newsroom
  url: https://edotenv.com/?tab=news
created: '2026-12-15'
description: EdotEnv, Inc. is a Y Combinator-backed company that turns financial markets into datasets for enterprises. Its stated mission is to use financial markets at scale to build software for increasingly challenging financial time-series data, treating markets as realistic, ever-harder environments (described on YC as quant finance environments and services, 'markets as datasets to hillclimb'). It offers financial data and software services and is also backed by Coinbase Ventures, Betaworks and Twelve Below. No public API, developer documentation or developer portal is published on edotenv.com; contact is via info@edotenv.com.
image: https://bookface-images.s3.amazonaws.com/small_logos/a53586c9aacc3d5c0003f5bde0beb3535a3613f6.png
layout: provider
modified: '2026-12-15'
name: EdotEnv
nav: Providers
network: true
overview: EdotEnv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, Financial Markets, Time Series, and Datasets.
plans:
- name: EdotEnv Plans Pricing
  plan_count: 0
  slug: edotenv-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: EdotEnv Rate Limits
  slug: edotenv-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: EdotEnv Domain Security
  slug: edotenv-domain-security
  summary_line: TLSv1.3
slug: edotenv
tags:
- Company
- Financial Data
- Financial Markets
- Time Series
- Datasets
- Quantitative Finance
- Y Combinator
website: https://edotenv.com
---
