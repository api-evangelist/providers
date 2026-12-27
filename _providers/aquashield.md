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
- group: company
  title: ''
  type: Website
  url: https://aquashieldai.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aquashieldai
- group: auth
  href: https://artifacts.apis.io/aquashield/security/aquashield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquashield-domain-security.yml
created: '2026-07-17'
description: AquaShield is a Y Combinator-backed (Spring 2026 / P26 batch) startup building AI-driven water leak detection for buildings and large real estate portfolios. Non-invasive sensors clamp onto existing pipes in minutes with no pipe cutting, retrofits, or downtime; the platform learns each building's normal water-flow patterns and flags anomalies in real time before they escalate into costly damage. Water damage is the largest preventable loss in real estate — more than fire and theft combined. Founded by former MIT and Harvard/EPFL robotics researchers Paul Beckers (CEO) and Marguerite Benoist (CTO), the company is based in San Francisco and works with some of the largest residential portfolios in the world. This profile was surfaced as a Y Combinator portfolio company and added to the API Evangelist network; AquaShield currently publishes a marketing site only and does not yet expose a public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aquashield.png
layout: provider
modified: '2026-07-18'
name: AquaShield
nav: Providers
network: true
overview: AquaShield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Leak Detection, IoT, and Sensors.
random_paper: 17
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aquashield/aquashield-2026-10-11T175721.png
security:
- kind: domain-security
  name: AquaShield Domain Security
  slug: aquashield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aquashield
tags:
- Company
- Water
- Leak Detection
- IoT
- Sensors
- Real Estate
- PropTech
- Artificial Intelligence
- Y Combinator
website: https://aquashieldai.com
---
