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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vedur/hosts/vedur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vedur-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: http://www.vedur.is/media/vedurstofan/utgafa/VI_skyrsla_2025-006.pdf
- group: company
  title: ''
  type: Blog
  url: https://blog.vedur.is/
- group: auth
  href: https://artifacts.apis.io/vedur/security/vedur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vedur.is/
coverage:
  checked: '2026-10-28'
  detail: The provider website presents only HTML pages with no discoverable machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.vedur.is/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Vedurstofa Islands (Icelandic Meteorological Office) provides weather forecasts, observations, alerts, and climate data for Iceland. The public website offers detailed forecasts, radar maps, earthquake information, flood warnings, and marine conditions. It serves citizens, researchers, and developers with up-to-date meteorological data and links to APIs and data services.
layout: provider
modified: '2026-10-28'
name: Vedurstofa Islands
nav: Providers
network: true
overview: 'Vedurstofa Islands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Meteorology, Iceland, Forecast, and Data.


  Vedurstofa Islands'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iceland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vedur/vedur-2026-11-03T145631.png
security:
- kind: domain-security
  name: Vedurstofa Islands Domain Security
  slug: vedur-domain-security
  summary_line: TLSv1.3
slug: vedur
tags:
- Weather
- Meteorology
- Iceland
- Forecast
- Data
website: https://vedur.is/
---
