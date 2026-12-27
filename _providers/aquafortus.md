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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aquafortus/security/aquafortus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquafortus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquafortus.net/
- group: company
  title: ''
  type: Blog
  url: https://aquafortus.net/news/
- group: operate
  title: ''
  type: Support
  url: https://aquafortus.net/contact/
created: '2026-07-17'
description: Aquafortus Technologies is a New Zealand-based deep-tech water treatment company that develops patented non-thermal, zero-liquid-discharge (ZLD) desalination technology for high-salinity industrial brines. Its ABX system uses a solvent-extraction and membrane-filtration process at ambient temperatures to turn up to 98% of high-salinity brine into fresh water while using significantly less energy than thermal alternatives, and can expose, isolate and extract valuable metals and minerals (lithium, copper, magnesium salts and others) from the treated brine. The company targets cooling towers, mining, oil and gas, inland desalination, flue-gas desulphurisation and other high-volume, high-salinity industrial processes. Aquafortus is backed by deep tech venture firm DCVC and Novo Holdings, and was added to the API Evangelist network as a portfolio-lead stub; it publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aquafortus.png
layout: provider
modified: '2026-07-18'
name: Aquafortus
nav: Providers
network: true
overview: 'Aquafortus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Treatment, Desalination, Cleantech, and Zero Liquid Discharge.


  Aquafortus'' developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 19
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
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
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
screenshot: https://apis.io/screenshots/aquafortus/aquafortus-2026-07-25T200949.png
security:
- kind: domain-security
  name: Aquafortus Domain Security
  slug: aquafortus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aquafortus
tags:
- Company
- Water Treatment
- Desalination
- Cleantech
- Zero Liquid Discharge
- Brine Management
- Resource Recovery
- Deep Tech
website: https://aquafortus.net/
---
