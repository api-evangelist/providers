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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FreeToGame Agentic Access
  operation_count: 3
  slug: freetogame-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.freetogame.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Browse and retrieve free-to-play game listings and details.
  name: FreeToGame Games API
  slug: freetogame-games-api
artifact_total: 9
collections:
- collection_type: open
  name: FreeToGame Games API
  slug: open-freetogame-games-api
- collection_type: open
  name: FreeToGame API
  slug: open-freetogame
common:
- group: commercial
  href: https://artifacts.apis.io/freetogame/plans/freetogame-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freetogame-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freetogame/rate-limits/freetogame-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freetogame-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freetogame/finops/freetogame-finops.yml
  title: ''
  type: FinOps
  url: finops/freetogame-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.freetogame.com/rss/games
- group: agent
  href: https://artifacts.apis.io/freetogame/agentic-access/freetogame-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freetogame-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freetogame/security/freetogame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freetogame-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FreeToGame
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freetogame
- group: company
  title: ''
  type: Website
  url: https://www.freetogame.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.freetogame.com/api-doc
created: '2025-02-08'
description: FreeToGame is a platform that offers a wide selection of free-to-play online games for gamers to enjoy.
finops:
- has_sources: false
  method: generated
  name: FreeToGame Finops
  primary_unit: request
  service_category: API
  slug: freetogame-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freetogame.png
layout: provider
modified: '2026-10-06'
name: FreeToGame
nav: Providers
network: true
overview: 'FreeToGame publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Games API. Tagged areas include Games and Gaming.


  The FreeToGame catalog on APIs.io includes 1 Spectral governance ruleset.


  FreeToGame''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: FreeToGame Plans Pricing
  plan_count: 3
  slug: freetogame-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: FreeToGame Rate Limits
  slug: freetogame-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FreeToGame API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: freetogame-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 21.9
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
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/freetogame/freetogame-2026-06-20T181535.png
security:
- kind: domain-security
  name: FreeToGame Domain Security
  slug: freetogame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freetogame
tags:
- Games
- Gaming
website: https://www.freetogame.com/
---
