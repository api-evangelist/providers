---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Minerstat Agentic Access
  operation_count: 1
  slug: minerstat-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.minerstat.com/v2
  baseurl_source: declared
  description: Mining pool data
  name: Minerstat Pools API
  slug: minerstat-pools-api
artifact_total: 10
collections:
- collection_type: open
  name: Minerstat Mining Pools API
  slug: open-minerstat-pools-api
- collection_type: open
  name: Minerstat Mining Pools API
  slug: open-minerstat
common:
- group: commercial
  href: https://artifacts.apis.io/minerstat/plans/minerstat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minerstat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/minerstat/rate-limits/minerstat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/minerstat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/minerstat/finops/minerstat-finops.yml
  title: ''
  type: FinOps
  url: finops/minerstat-finops.yml
- group: company
  title: ''
  type: Website
  url: https://minerstat.com
- group: agent
  href: https://artifacts.apis.io/minerstat/agentic-access/minerstat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minerstat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/minerstat/security/minerstat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minerstat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/minerstat/authentication/minerstat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minerstat-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minerstat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/minerstatcom
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/@minerstat
created: '2025-03-01'
description: Minerstat mining pools API is a public API that allows you to obtain basic information about different mining pools that are listed on minerstat. This documentation will help you understand which data is available in the public API and how the data can be used. Before you continue with reading this documentation and using this API, please read terms and conditions carefully and follow them appropriately as by using our API you agree with the terms and conditions.
finops:
- has_sources: false
  method: generated
  name: Minerstat Finops
  primary_unit: request
  service_category: API
  slug: minerstat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/minerstat.png
layout: provider
modified: '2026-09-16'
name: Minerstat
nav: Providers
network: true
overview: 'Minerstat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Pools API. Tagged areas include Mining, Cryptocurrency, and Mining Pools.


  The Minerstat catalog on APIs.io includes 1 Spectral governance ruleset.


  Minerstat''s developer surface includes authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Minerstat Plans Pricing
  plan_count: 3
  slug: minerstat-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Minerstat Rate Limits
  slug: minerstat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Minerstat API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: minerstat-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 26.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/minerstat/minerstat-2026-06-20T185609.png
security:
- kind: authentication
  name: Minerstat Authentication
  slug: minerstat-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Minerstat Domain Security
  slug: minerstat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minerstat
tags:
- Mining
- Cryptocurrency
- Mining Pools
website: https://minerstat.com
---
