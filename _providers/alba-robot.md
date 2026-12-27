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
  url: https://alba-robot.com/
- group: company
  title: ''
  type: Blog
  url: https://alba-robot.com/news/
- group: operate
  title: ''
  type: Support
  url: https://alba-robot.com/contatti/
- group: agent
  href: https://artifacts.apis.io/alba-robot/llms/alba-robot-llms.txt
  title: Alba Robot llms.txt
  type: LLMsTxt
  url: llms/alba-robot-llms.txt
- group: agent
  href: https://artifacts.apis.io/alba-robot/well-known/alba-robot-well-known.yml
  title: Alba Robot well-known index
  type: WellKnown
  url: well-known/alba-robot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/alba-robot/security/alba-robot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alba-robot-domain-security.yml
created: '2026-07-17'
description: ALBA Robot is a Turin, Italy based autonomous micro-mobility company building a fleet of self-driving robots for indoor and pedestrian spaces such as airports, hospitals, and large facilities. Its product line includes ALBA One, ALBA Ride, ALBA Ride +, and the ALBA Caddie autonomous baggage transport robot, and it layers digital services such as Digital Twins and Digital Out-of-Home (DOOH) advertising on top of the mobility platform. ALBA Robot runs pilots and deployments with airports including Cagliari, London Gatwick, Dallas, Milan, Turin, and Dubai (with dnata), and operates from Turin with a US presence in Detroit, Michigan. Surfaced as a Techstars portfolio company and added to the API Evangelist network. As of this enrichment pass the company publishes no public API, developer portal, OpenAPI, SDKs, or GitHub organization; it is a hardware/robotics fleet operator rather than an API provider.
image: https://alba-robot.com/wp-content/uploads/2026/02/logo-seo.png
layout: provider
modified: '2026-07-17'
name: Alba Robot
nav: Providers
network: true
overview: 'Alba Robot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Mobility, Micromobility, and Airports.


  Alba Robot''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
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
    developer_ergonomics: 1.2
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alba-robot/alba-robot-2026-07-25T195539.png
security:
- kind: domain-security
  name: Alba Robot Domain Security
  slug: alba-robot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alba-robot
tags:
- Company
- Robotics
- Autonomous Mobility
- Micromobility
- Airports
- Fleet Management
- Digital Twin
- Italy
website: https://alba-robot.com/
---
