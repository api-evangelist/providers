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
- description: Memco enables AI agents to share knowledge across a platform while maintaining security and privacy controls, providing collective memory capabilities for AI-powered applications.
  name: Memco API
  slug: memco-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/memco/plans/memco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memco/rate-limits/memco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/memco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/memco/finops/memco-finops.yml
  title: ''
  type: FinOps
  url: finops/memco-finops.yml
- group: auth
  href: https://artifacts.apis.io/memco/security/memco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.memco.ai/
- group: company
  title: ''
  type: Blog
  url: https://memco.ai/rss.xml
created: '2026-01-02'
description: Memco transforms platforms into hubs of shared knowledge by enabling AI agents to learn from each other while maintaining security and privacy. It provides a platform for collective AI memory management.
finops:
- has_sources: false
  method: generated
  name: Memco Finops
  primary_unit: request
  service_category: API
  slug: memco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memco.png
layout: provider
modified: '2026-04-28'
name: Memco
nav: Providers
network: true
overview: 'Memco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Artificial Intelligence, Knowledge Management, and Memory.


  Memco''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Memco Plans Pricing
  plan_count: 3
  slug: memco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Memco Rate Limits
  slug: memco-rate-limits
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memco/memco-2026-06-20T185134.png
security:
- kind: domain-security
  name: Memco Domain Security
  slug: memco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memco
tags:
- Agents
- Artificial Intelligence
- Knowledge Management
- Memory
website: https://www.memco.ai/
---
