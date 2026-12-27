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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brightsource-energy/security/brightsource-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightsource-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brightsource-energy/llms/brightsource-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightsource-energy-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.brightsourceenergy.com/
- group: company
  title: ''
  type: About
  url: https://www.brightsourceenergy.com/about-us
- group: other
  title: ''
  type: Product
  url: https://www.brightsourceenergy.com/product
- group: company
  title: ''
  type: Blog
  url: https://www.brightsourceenergy.com/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightsourceenergy.com/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://www.brightsourceenergy.com/contact-us
- group: other
  title: ''
  type: Email
  url: mailto:info@brightsourceenergy.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brightsource-energy/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/brightsource-energy_stock/
created: '2026-08-02'
description: BrightSource Energy is a renewable energy technology company founded in 2006, historically known as a pioneer of utility-scale Concentrated Solar Power (CSP) — it designed, developed and built the 377 MW Ivanpah Solar Electric Generating System in California along with CSP projects in Israel, Dubai and South Africa. In 2022 the company transformed into a software business and now commercializes OASES, a cloud-based, AI-powered Energy Management System (EMS) that forecasts, optimizes and dispatches portfolios of photovoltaics, battery energy storage (BESS), wind, microgrids and EV charging. OASES combines physics-based digital twins, big-data analytics and sensor fusion with an on-site SCADA edge controller ("OASES Gateway + IoT") to run asset management, energy-market bidding and arbitrage, PPA management, grid services and frequency regulation. Engineering is based in Jerusalem, Israel, with a UK office in London. BrightSource does not publish a public developer program, API
  documentation or machine-readable API contract as of August 2026.
image: https://static.wixstatic.com/media/a08989_f5693b7905424ca1938e5f3c83469857~mv2.png
layout: provider
modified: '2026-08-02'
name: BrightSource Energy
nav: Providers
network: true
overview: 'BrightSource Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Energy Management, and Solar.


  BrightSource Energy''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 13.2
      score: 2.6
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.35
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightsource-energy/brightsource-energy-2026-08-07T162816.png
security:
- kind: domain-security
  name: BrightSource Energy Domain Security
  slug: brightsource-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightsource-energy
tags:
- Company
- Energy
- Renewable Energy
- Energy Management
- Solar
- Battery Storage
- Grid Services
- Energy Trading
- Artificial Intelligence
- Israel
website: https://www.brightsourceenergy.com/
---
