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
- description: API for tracking airline Starlink devices.
  name: Airliner Starlink Tracker API
  slug: airliner-starlink-tracker-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/airlinestarlinktracker-com/llms/airlinestarlinktracker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airlinestarlinktracker-com-llms.txt
- group: other
  href: https://artifacts.apis.io/airlinestarlinktracker-com/hosts/airlinestarlinktracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airlinestarlinktracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/airlinestarlinktracker-com/vendors/airlinestarlinktracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airlinestarlinktracker-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/airlinestarlinktracker-com/security/airlinestarlinktracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airlinestarlinktracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airlinestarlinktracker.com/
coverage:
  checked: '2026-11-01'
  detail: No public API documentation or machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://airlinestarlinktracker.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Airline Starlink Tracker provides a comprehensive, publicly accessible database tracking the deployment of SpaceX Starlink satellite internet across major airlines worldwide. The site lists which airlines have Starlink Wi‑Fi installed, details per aircraft, fleet coverage, and offers tools to check individual flights and routes for connectivity. It aggregates data from airline announcements, flight tracking, and user reports to give travelers up‑to‑date information on in‑flight internet availability.
image: https://airlinestarlinktracker.com/static/social-image-hub.webp
layout: provider
modified: '2026-11-01'
name: Airline Starlink Tracker
nav: Providers
network: true
overview: Airline Starlink Tracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Satellite, Wi-Fi, Data, and Tracking.
random_paper: 4
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/airlinestarlinktracker-com/airlinestarlinktracker-com-2026-12-08T092358.png
security:
- kind: domain-security
  name: Airline Starlink Tracker Domain Security
  slug: airlinestarlinktracker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airlinestarlinktracker-com
tags:
- Aviation
- Satellite
- Wi-Fi
- Data
- Tracking
website: https://airlinestarlinktracker.com/
---
