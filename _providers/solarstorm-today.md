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
- description: Provides real-time space weather data via a public MCP server. No OpenAPI spec is published; the API is documented on the About page.
  name: Solar Storm Today API
  slug: solar-storm-today-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/solarstorm-today/llms/solarstorm-today-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solarstorm-today-llms.txt
- group: other
  href: https://artifacts.apis.io/solarstorm-today/hosts/solarstorm-today-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solarstorm-today-hosts.yml
- group: auth
  href: https://artifacts.apis.io/solarstorm-today/security/solarstorm-today-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solarstorm-today-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solarstorm.today/
- group: docs
  title: ''
  type: Documentation
  url: https://solarstorm.today/about.html
- group: operate
  title: ''
  type: FAQ
  url: https://solarstorm.today/faq.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solarstorm.today/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://solarstorm.today/mcp/
coverage:
  checked: '2026-11-25'
  detail: The provider documents its MCP API on a web page but does not publish any OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://solarstorm.today/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Solar Storm Today provides a free, real-time space weather dashboard that translates solar activity data into simple health recommendations. It aggregates NOAA SWPC data such as Kp index, X‑ray flux, and forecasts, offering actionable tips for everyday people to understand how geomagnetic storms may affect wellbeing. The project is run by an independent enthusiast in Austria, offering alerts, forecasts, and health guidance without medical claims.
image: https://solarstorm.today/og-en.png
layout: provider
modified: '2026-11-24'
name: Solar Storm Today
nav: Providers
network: true
overview: 'Solar Storm Today is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Space Weather, Health, Dashboards, Real-Time, and Open Data.


  Solar Storm Today''s developer surface includes documentation, FAQ, API reference, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solar Storm Today Domain Security
  slug: solarstorm-today-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solarstorm-today
tags:
- Space Weather
- Health
- Dashboards
- Real-Time
- Open Data
website: https://solarstorm.today/
---
