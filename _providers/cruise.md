---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/cruise/hosts/cruise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cruise-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cruise/security/cruise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cruise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcruise.com/
coverage:
  checked: '2026-10-20'
  detail: getcruise.com serves an invalid TLS certificate and 301-redirects to gm.com/innovation/path-to-autonomous after GM ended Cruise robotaxi development; api.getcruise.com answers nothing and no developer surface exists.
  evidence:
  - status: 301
    url: https://getcruise.com/
  - status: 301
    url: http://getcruise.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: Cruise was an autonomous-vehicle (robotaxi) company founded in 2013 and majority-owned by General Motors, building self-driving technology and operating driverless ride-hail services in San Francisco and other U.S. cities. Backed by GM, Honda, SoftBank Vision Fund, Spark Capital, Y Combinator and others, Cruise suspended operations after a 2023 incident and, in December 2024, GM announced it would end robotaxi development and fold the Cruise team into GM's own autonomous and driver-assistance programs. As of 2026 the getcruise.com domain 301-redirects to GM's autonomous-driving pages. Cruise never published a public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cruise.png
layout: provider
modified: '2026-07-18'
name: Cruise
nav: Providers
network: true
overview: Cruise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Autonomous Vehicles, Robotaxi, and Self-Driving.
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cruise/cruise-2026-07-25T210818.png
security:
- kind: domain-security
  name: Cruise Domain Security
  slug: cruise-domain-security
  summary_line: DMARC
slug: cruise
tags:
- Company
- Frontier Tech
- Autonomous Vehicles
- Robotaxi
- Self-Driving
- Automotive
- Mobility
- General Motors
website: https://getcruise.com/
---
