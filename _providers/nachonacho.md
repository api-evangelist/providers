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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NachoNacho is a SaaS procurement and subscription management marketplace helping businesses discover, buy, and manage software subscriptions.
  name: NachoNacho
  slug: nachonacho
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/nachonacho/plans/nachonacho-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nachonacho-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nachonacho/rate-limits/nachonacho-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nachonacho-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nachonacho/finops/nachonacho-finops.yml
  title: ''
  type: FinOps
  url: finops/nachonacho-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nachonacho.com/feed/
- group: auth
  href: https://artifacts.apis.io/nachonacho/security/nachonacho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nachonacho-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nachonacho-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nachonacho
- group: company
  title: ''
  type: Website
  url: https://www.nachonacho.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.nachonacho.com/resources
created: '2026-03-27'
description: NachoNacho is a SaaS procurement and subscription management marketplace helping businesses discover, buy, and manage software subscriptions.
finops:
- has_sources: false
  method: generated
  name: NachoNacho Finops
  primary_unit: request
  service_category: API
  slug: nachonacho-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nachonacho.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nachonacho.com over HTTP.
  name: NachoNacho MCP Server
  slug: nachonacho
modified: '2026-10-06'
name: NachoNacho
nav: Providers
network: true
overview: 'NachoNacho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Procurement and Subscription Management.


  NachoNacho''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: NachoNacho Plans Pricing
  plan_count: 3
  slug: nachonacho-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: NachoNacho Rate Limits
  slug: nachonacho-rate-limits
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 11.9
  previous_composite: 6.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/nachonacho/nachonacho-2026-06-20T185926.png
security:
- kind: domain-security
  name: NachoNacho Domain Security
  slug: nachonacho-domain-security
  summary_line: TLSv1.2 · DMARC
slug: nachonacho
tags:
- SaaS Procurement
- Subscription Management
website: https://www.nachonacho.com
---
