---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/fanduel/security/fanduel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fanduel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fanduel/security/fanduel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanduel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fanduel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fanduel
- group: company
  title: ''
  type: Website
  url: https://www.fanduel.com/
- group: other
  title: ''
  type: AffiliatesProgram
  url: https://www.fanduelpartners.com/
- group: commercial
  href: https://artifacts.apis.io/fanduel/plans/fanduel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fanduel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fanduel/rate-limits/fanduel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fanduel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fanduel/finops/fanduel-finops.yml
  title: ''
  type: FinOps
  url: finops/fanduel-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://www.fanduel.com/llms.txt
created: '2026-05-08'
description: FanDuel is a major US sports betting and daily fantasy sports operator (FanDuel Sportsbook, FanDuel Casino, FanDuel Fantasy, FanDuel TV). FanDuel does not publish a public developer REST API for its sportsbook, casino, or fantasy products. Internal/private APIs power the apps and a Sportradar/SBTech-derived trading stack but are not available to third-party developers.
finops:
- has_sources: true
  method: generated
  name: FanDuel Finops
  primary_unit: ''
  service_category: Sports Betting / DFS
  slug: fanduel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fanduel.png
layout: provider
modified: '2026-05-08'
name: FanDuel
nav: Providers
network: true
overview: FanDuel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Betting, Daily Fantasy Sports, Sportsbook, Casinos, and Gaming.
plans:
- name: FanDuel Plans Pricing
  plan_count: 1
  slug: fanduel-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: FanDuel Rate Limits
  slug: fanduel-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fanduel/fanduel-2026-06-20T181034.png
security:
- kind: domain-security
  name: FanDuel Domain Security
  slug: fanduel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FanDuel Vulnerability Disclosure
  slug: fanduel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fanduel
tags:
- Sports Betting
- Daily Fantasy Sports
- Sportsbook
- Casinos
- Gaming
- Regulated
- Sports
website: https://www.fanduel.com/
---
