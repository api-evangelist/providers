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
- description: 7Timer! provides free, web‑based numerical weather forecasts worldwide, derived from the NOAA/GFS model. It offers high‑resolution data for astronomers, meteorologists and civil users, including cloud
  name: 7Timer!
  slug: 7timer
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/7timer/hosts/7timer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/7timer-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://github.com/Yeqzids/7timer-issues/wiki/News
- group: auth
  href: https://artifacts.apis.io/7timer/security/7timer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7timer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.7timer.info/doc.php?lang=en
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-20'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: http://www.7timer.info/doc.php?lang=en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: 7Timer! provides free, web‑based numerical weather forecasts worldwide, derived from the NOAA/GFS model. It offers high‑resolution data for astronomers, meteorologists and civil users, including cloud cover, seeing, transparency and temperature forecasts updated four times daily. The service is maintained by the Shanghai Astronomical Observatory of the Chinese Academy of Sciences and has been operating since 2005.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/7timer.png
layout: provider
modified: '2026-05-28'
name: 7Timer!
nav: Providers
network: true
overview: 7Timer! is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Public APIs, Astronomy, Forecast, and Open Data.
random_paper: 0
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7timer/7timer-2026-06-20T162848.png
security:
- kind: domain-security
  name: 7Timer! Domain Security
  slug: 7timer-domain-security
  summary_line: TLSv1.3
slug: 7timer
tags:
- Weather
- Public APIs
- Astronomy
- Forecast
- Open Data
website: http://www.7timer.info/doc.php?lang=en
---
