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
  href: https://artifacts.apis.io/pulse-active-stations-network/hosts/pulse-active-stations-network-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pulse-active-stations-network-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pulse-active-stations-network/security/pulse-active-stations-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulse-active-stations-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.getpulse.in/
coverage:
  checked: '2026-12-23'
  detail: The company's only website, getpulse.in (as listed on its Y Combinator profile), now answers with a JavaScript redirect to a /lander domain-parking page advertising 'fitness app' searches, and no developer docs, API host or other owned site exists.
  evidence:
  - status: 200
    url: http://www.getpulse.in/
  - status: 200
    url: https://getpulse.in/
  - status: 301
    url: http://www.getpulse.in/lander
  reason: defunct
  state: none
created: '2026-12-23'
description: Pulse Active Stations Network is a Hyderabad, India health-tech company (Y Combinator Winter 2019) that set up a network of connected, IoT-enabled "Make in India" smart health kiosks placed in railway stations, bus stops, airports, malls and hospitals, screening people for non-communicable disease risk factors such as obesity and hypertension. Its only known website, getpulse.in, now serves a domain-parking lander, and no public developer program or API surface was found.
layout: provider
modified: '2026-12-23'
name: Pulse Active Stations Network
nav: Providers
network: true
overview: Pulse Active Stations Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, IoT, Health Kiosks, and India.
random_paper: 27
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pulse Active Stations Network Domain Security
  slug: pulse-active-stations-network-domain-security
  summary_line: TLSv1.3
slug: pulse-active-stations-network
tags:
- Company
- Health Tech
- IoT
- Health Kiosks
- India
- Health Screening
website: http://www.getpulse.in/
---
