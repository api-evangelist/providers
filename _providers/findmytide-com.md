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
- description: Find My Tide provides tide and surf forecasts via its API.
  name: Find My Tide API
  slug: find-my-tide-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/findmytide-com/llms/findmytide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findmytide-com-llms.txt
- group: other
  href: https://artifacts.apis.io/findmytide-com/hosts/findmytide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findmytide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findmytide-com/vendors/findmytide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findmytide-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://findmytide.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findmytide.com/privacy
- group: auth
  href: https://artifacts.apis.io/findmytide-com/security/findmytide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findmytide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findmytide.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite API reference pages.
  evidence:
  - status: 405
    url: https://api.findmytide.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Find My Tide provides free tide times and seven‑day tide forecasts for over 4,500 stations across the United States and Canada. Users can search any beach, port, or town without ads or account requirements. The service offers accurate, up‑to‑date tidal information for recreational and professional maritime activities, supporting planning for surfing, fishing, boating, and coastal research.
image: https://findmytide.com/favicon.ico
layout: provider
modified: '2026-11-08'
name: Find My Tide
nav: Providers
network: true
overview: 'Find My Tide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include TIDE, Weather, Marine, Forecast, and Free.


  Find My Tide''s developer surface includes support and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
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
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Find My Tide Domain Security
  slug: findmytide-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: findmytide-com
tags:
- TIDE
- Weather
- Marine
- Forecast
- Free
website: https://findmytide.com/
---
