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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides weather data via MCP JSON-RPC tools list and endpoints.
  name: Weather API
  slug: weather-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/weatherthatdoesntsuck-com/llms/weatherthatdoesntsuck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weatherthatdoesntsuck-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/weatherthatdoesntsuck-com/well-known/weatherthatdoesntsuck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weatherthatdoesntsuck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/weatherthatdoesntsuck-com/hosts/weatherthatdoesntsuck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weatherthatdoesntsuck-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weatherthatdoesntsuck.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weatherthatdoesntsuck.com/privacy/
- group: auth
  href: https://artifacts.apis.io/weatherthatdoesntsuck-com/security/weatherthatdoesntsuck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weatherthatdoesntsuck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weatherthatdoesntsuck.com/
created: '2026-11-28'
description: Weather That Doesn't Suck provides plain‑talk weather forecasts that combine data from the U.S. National Weather Service and Open‑Meteo. The service offers daily, run‑and‑ride, commute, hunt‑and‑fish, home‑and‑yard, and build‑and‑finish lenses, each delivering a concise sentence‑first forecast followed by detailed numbers. It is a fully owned subsidiary of the Climate Science Division of The Lumber Outlet Group, operates without ads or trackers, and offers its forecasts for free without requiring an account.
image: https://weatherthatdoesntsuck.com/og.png
layout: provider
modified: '2026-11-28'
name: Weather That Doesn't Suck
nav: Providers
network: true
overview: Weather That Doesn't Suck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Forecast, Free, No Ads, and Open Data.
random_paper: 0
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Weather That Doesn't Suck Domain Security
  slug: weatherthatdoesntsuck-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weatherthatdoesntsuck-com
tags:
- Weather
- Forecast
- Free
- No Ads
- Open Data
website: https://weatherthatdoesntsuck.com/
---
