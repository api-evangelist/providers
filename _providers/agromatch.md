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
  url: https://agromatch.cl
- group: company
  title: ''
  type: Blog
  url: https://agromatch.cl/noticias
- group: start
  title: ''
  type: SignUp
  url: https://app.agromatch.cl/
- group: operate
  title: ''
  type: Support
  url: mailto:contacto@agromatch.cl
- group: auth
  href: https://artifacts.apis.io/agromatch/security/agromatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agromatch-domain-security.yml
created: '2026-07-17'
description: AgroMatch is a Chilean agricultural technology (AgTech) platform, founded in 2018 and backed by 500 Global, that connects farmers, agricultural contractors, and machinery owners in a single collaborative marketplace. Often described as the "Airbnb of agricultural machinery," it lets machinery owners lease idle equipment (tractors, implements, portable bins) during low-use periods to farmers in regions whose seasons do not coincide, and lets farmers contract or offer agricultural services such as harvesting, soil preparation, and crop applications. The platform also supports buying and selling new and used machinery, operative leasing, and supplier networking, using artificial intelligence and IoT to match demand for machinery with available supply. AgroMatch reports more than 400 B2B customers across Chile and Perú with operations extending to the US, Colombia, and Mexico. The company operates as a web and mobile application at app.agromatch.cl; no public developer API, OpenAPI
  specification, or developer portal is published as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agromatch.png
layout: provider
modified: '2026-07-17'
name: AgroMatch
nav: Providers
network: true
overview: 'AgroMatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Agriculture, Marketplace, and Machinery Rental.


  AgroMatch''s developer surface includes engineering blog, signup flow, support, and 2 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/agromatch/agromatch-2026-07-25T195322.png
security:
- kind: domain-security
  name: AgroMatch Domain Security
  slug: agromatch-domain-security
  summary_line: TLSv1.3
slug: agromatch
tags:
- Company
- AgTech
- Agriculture
- Marketplace
- Machinery Rental
- Agricultural Services
- IoT
- Chile
website: https://agromatch.cl
---
