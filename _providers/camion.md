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
  url: https://www.camion.energy/
- group: company
  title: ''
  type: About
  url: https://www.camion.energy/about
- group: other
  title: ''
  type: Product
  url: https://www.camion.energy/product
- group: company
  title: ''
  type: Blog
  url: https://www.camion.energy/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.camion.energy/@/page/a4wuQJ06jMU5EqH6
- group: company
  title: ''
  type: Careers
  url: https://camion.notion.site/Jobs-board-bc93878626f3484a8b254cede1676b4a
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/camion-energy
- group: auth
  href: https://artifacts.apis.io/camion/security/camion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/camion/llms/camion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/camion-llms.txt
- group: other
  href: https://artifacts.apis.io/camion/privacy/camion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camion-privacy-policy.yml
created: '2026-07-17'
description: 'Camion is an infrastructure-intelligence platform accelerating the electrification of real estate portfolios. Its AI-driven platform indexes properties by their readiness and potential for electrification, forecasts energy demand, and optimizes the placement of solar, storage, and EV-charging infrastructure so the largest real estate owners and infrastructure developers can underwrite and deploy energy upgrades at scale. Camion positions itself as an "always-on energy department" that delivers consultant-grade investment cases without manual dashboard monitoring. Founded in 2023 and based in London, Camion raised a EUR 2.7M pre-seed round led by EQT Ventures in April 2024. Sector: energy-and-environmental. This profile was added to the API Evangelist network as a portfolio-lead stub; Camion publishes no public developer or API surface at this time.'
image: https://camionenergy.imgix.net/media/pages/home/bbbe60e395-1709759771/628px__fast-pace_road-1.jpg?auto=format&w=1200&h=630&quality=80&crop=center
layout: provider
modified: '2026-07-18'
name: Camion
nav: Providers
network: true
overview: 'Camion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy And Environmental, Electrification, Real Estate, and EV Charging.


  Camion''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/camion/camion-2026-07-25T204314.png
security:
- kind: domain-security
  name: Camion Domain Security
  slug: camion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: camion
tags:
- Company
- Energy And Environmental
- Electrification
- Real Estate
- EV Charging
- Cleantech
- Infrastructure Intelligence
- Energy Transition
website: https://www.camion.energy/
---
