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
  url: https://ionadrones.com/
- group: company
  title: ''
  type: Blog
  url: https://ionadrones.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://ionadrones.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://ionadrones.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ionadrones.com/policy/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/iona/security/iona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iona-domain-security.yml
created: '2026-07-17'
description: IONA (IONA Drones) is a UK-based autonomous drone delivery company building the full technology stack for logistics operators. Its tilt-rotor Sonnet aircraft performs VTOL from compact sites and carries up to 20 parcels up to 200 km per autonomous flight. IONA pairs the aircraft with an onboard autonomy operating system, GPS/LiDAR sensor-fusion precision landing, a SORA-aligned BVLOS compliance engine, an operations centre for real-time fleet monitoring and analytics, and a digital twin for simulation and predictive maintenance. The platform integrates with existing TMS/WMS logistics systems and targets healthcare, rural/remote, express e-commerce, industrial, and maritime delivery. Backed by Techstars.
image: https://ionadrones.com/wp-content/uploads/2026/01/iona1.webp
layout: provider
modified: '2026-07-19'
name: IONA
nav: Providers
network: true
overview: 'IONA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Logistics, Delivery, and Autonomous Vehicles.


  IONA''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.08
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iona/iona-2026-07-25T222824.png
security:
- kind: domain-security
  name: IONA Domain Security
  slug: iona-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iona
tags:
- Company
- Drones
- Logistics
- Delivery
- Autonomous Vehicles
- Aviation
- Robotics
- Healthcare Logistics
website: https://ionadrones.com/
---
