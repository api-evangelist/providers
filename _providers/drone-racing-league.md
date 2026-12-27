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
- group: auth
  href: https://artifacts.apis.io/drone-racing-league/security/drone-racing-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drone-racing-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedroneracingleague.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thedroneracingleague.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thedroneracingleague.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thedroneracingleague
- group: agent
  href: https://artifacts.apis.io/drone-racing-league/llms/drone-racing-league-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drone-racing-league-llms.txt
created: '2026-08-04'
description: The Drone Racing League (DRL) is a New York-based professional drone racing property founded in 2015 by Nicholas Horbaczewski, staging first-person-view (FPV) races in which pilots fly identical, league-built quadcopters - the Racer series - through three-dimensional courses in stadiums, arenas and landmark venues at speeds above 80 mph. DRL designs its own racing drones, timing and telemetry hardware, produces and distributes its race broadcasts across NBC, Sky Sports, ProSiebenSat.1 and streaming platforms, and operates the DRL Simulator, an FPV racing game on Steam, PlayStation and Xbox that feeds the Swatch DRL Tryouts esports pipeline used to recruit professional pilots. The company was acquired by Infinite Reality (now Napster) in April 2024. DRL publishes no public developer portal, API documentation, SDKs or machine-readable API specification, and as of the 2026-08-04 enrichment pass its primary web properties (thedroneracingleague.com, drl.io) were not completing a
  TLS handshake.
layout: provider
modified: '2026-08-04'
name: Drone Racing League
nav: Providers
network: true
overview: Drone Racing League is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Esports, Drones, and Racing.
random_paper: 1
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Drone Racing League Domain Security
  slug: drone-racing-league-domain-security
  summary_line: DMARC
slug: drone-racing-league
tags:
- Company
- Sports
- Esports
- Drones
- Racing
- Media
- Entertainment
- Broadcasting
- Gaming
- Simulation
website: https://thedroneracingleague.com/
---
