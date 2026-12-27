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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/gamedayweather-app/changelog/gamedayweather-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gamedayweather-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gamedayweather-app/llms/gamedayweather-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamedayweather-app-llms.txt
- group: other
  href: https://artifacts.apis.io/gamedayweather-app/hosts/gamedayweather-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gamedayweather-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamedayweather-app/vendors/gamedayweather-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gamedayweather-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamedayweather.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamedayweather.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gamedayweather.app/changelog
- group: auth
  href: https://artifacts.apis.io/gamedayweather-app/security/gamedayweather-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamedayweather-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamedayweather.app/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts found despite public documentation.
  evidence:
  - status: 200
    url: https://gamedayweather.app/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Game Day Weather provides NFL game‑day weather forecasts, indicating conditions such as CLEAR, WATCH, FLAG, DOME, and DOME before the lock. It aggregates National Weather Service data, Open‑Meteo, and stadium roof updates to give fans a quick snapshot of weather impact on games. Not affiliated with the NFL.
image: https://gamedayweather.app/og.jpg?week=9&v=2026-11-08T14%3A13%3A38Z
layout: provider
modified: '2026-11-09'
name: Game Day Weather
nav: Providers
network: true
overview: 'Game Day Weather is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, NFL, Sports, and Forecast.


  Game Day Weather''s developer surface includes changelog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gamedayweather-app/gamedayweather-app-2026-12-08T211327.png
security:
- kind: domain-security
  name: Game Day Weather Domain Security
  slug: gamedayweather-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gamedayweather-app
tags:
- Weather
- NFL
- Sports
- Forecast
website: https://gamedayweather.app/
---
