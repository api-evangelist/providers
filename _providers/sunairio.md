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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sunairio.com/feed/
- group: auth
  href: https://artifacts.apis.io/sunairio/security/sunairio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunairio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunairio.com/
- group: start
  title: ''
  type: Portal
  url: https://app.sunairio.com/
- group: start
  title: ''
  type: Login
  url: https://app.sunairio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sunairio.com/solutions/plans-pricing/
- group: operate
  title: ''
  type: Support
  url: https://sunairio.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://sunairio.com/knowledge-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunairio.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/sunairio/privacy/sunairio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunairio-privacy-policy.yml
created: '2026-07-17'
description: Sunairio is a grid forecasting company that provides integrated weather, climate, and energy insights for power markets. Its flagship platform, Sunairio ONE, generates 1,000-member ensemble forecasts across horizons from hourly to decadal, capturing extreme-weather and grid-stress scenarios that traditional forecasts miss. The company also publishes SHED (Sunairio High-resolution Earth Data), a proprietary historical weather dataset for the Continental US from 1950 to present at roughly 100x the resolution of ERA5, with asset-level wind and solar variability. Customers such as energy traders, grid operators, utility-scale asset developers, and demand-response aggregators access forecasts and data through a web UI, an API, and (on higher tiers) direct Snowflake data delivery. Founded in 2020 by Rob Cirincione, the company has been recognized by the National Science Foundation, American Clean Power, and EPRI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunairio.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sunairio.com over HTTP.
  name: Sunairio MCP Server
  slug: sunairio
modified: '2026-10-06'
name: Sunairio
nav: Providers
network: true
overview: 'Sunairio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Weather, Climate, and Forecasting.


  Sunairio''s developer surface includes developer portal, pricing, support, engineering blog, and 6 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 13.2
      score: 4.3
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunairio/sunairio-2026-09-02T161127.png
security:
- kind: domain-security
  name: Sunairio Domain Security
  slug: sunairio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunairio
tags:
- Company
- Energy
- Weather
- Climate
- Forecasting
- Grid
- Data
- Analytics
- Power Markets
website: https://sunairio.com/
---
