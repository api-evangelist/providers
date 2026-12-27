---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://gspacetech.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.gspace.com/ — a different registrable domain (gspacetech.com -> gspace.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/gilmour-space/security/gilmour-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gilmour-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gspacetech.com
created: '2026-07-17'
description: Gilmour Space Technologies is an Australian venture-backed space company headquartered on the Gold Coast in Queensland, founded in 2012 by brothers Adam and James Gilmour. The company designs and manufactures hybrid-propulsion orbital launch vehicles (the Eris rocket) and satellite platforms (the G-class / ElaraSat bus), and operates the Bowen Orbital Spaceport in North Queensland from which it is pursuing Australia's first sovereign orbital launch. Gilmour Space is backed by investors including Blackbird Ventures, Main Sequence Ventures, 500 Global, Fine Structure Ventures and HESTA. It is added to the API Evangelist network as a company profile; the company operates in aerospace and space launch and does not currently publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gilmour-space.png
layout: provider
modified: '2026-07-19'
name: Gilmour Space
nav: Providers
network: true
overview: Gilmour Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Rocket Launch, and Space Launch Vehicles.
random_paper: 16
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gilmour-space/gilmour-space-2026-07-25T215818.png
security:
- kind: domain-security
  name: Gilmour Space Domain Security
  slug: gilmour-space-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gilmour-space
tags:
- Company
- Space
- Aerospace
- Rocket Launch
- Space Launch Vehicles
- Satellite
- Manufacturing
- Deep Tech
- Australia
website: https://gspacetech.com
---
