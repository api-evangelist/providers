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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/polestar-cars/security/polestar-cars-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polestar-cars-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polestar-cars/security/polestar-cars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polestar-cars-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polestar.com
- group: company
  title: ''
  type: About
  url: https://www.polestar.com/global/about/
- group: other
  title: ''
  type: Cars
  url: https://www.polestar.com/global/cars/
- group: other
  title: ''
  type: Polestar2
  url: https://www.polestar.com/global/polestar-2/
- group: other
  title: ''
  type: Polestar3
  url: https://www.polestar.com/global/polestar-3/
- group: other
  title: ''
  type: Polestar4
  url: https://www.polestar.com/global/polestar-4/
- group: other
  title: ''
  type: Polestar5
  url: https://www.polestar.com/global/polestar-5/
- group: other
  title: ''
  type: Sustainability
  url: https://www.polestar.com/global/sustainability/
- group: company
  title: ''
  type: Newsroom
  url: https://media.polestar.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.polestar.com
- group: company
  title: ''
  type: Careers
  url: https://www.polestar.com/global/careers/
- group: operate
  title: ''
  type: Support
  url: https://www.polestar.com/global/support/
- group: other
  title: ''
  type: Charging
  url: https://www.polestar.com/global/charging/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/polestar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polestarcars
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PolestarCars
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@polestarcars
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/polestarcars
- group: company
  title: ''
  type: Blog
  url: https://www.polestar.com/global/news/
created: '2026-05-25'
description: Polestar is a Swedish premium electric performance car brand, originally spun out of Volvo Cars' Polestar Performance racing arm and now jointly owned by Volvo Cars and Zhejiang Geely Holding Group. Headquartered in Gothenburg, Sweden and publicly listed on Nasdaq (ticker PSNY) since 2022, Polestar designs and sells a lineup of battery-electric vehicles — Polestar 1 (discontinued hybrid GT), Polestar 2 (fastback), Polestar 3 (SUV manufactured in South Carolina and Chengdu), Polestar 4 (SUV coupe), and the upcoming Polestar 5 GT. The vehicles run a Google Automotive Services–based infotainment platform with Google built-in (Maps, Assistant, Play Store), and support NACS-compatible DC fast charging in North America. Polestar emphasizes sustainability through the Polestar 0 project (climate-neutral car by 2030) and partnerships with Circulor for battery traceability. Polestar does not currently publish or document a public developer API, SDK, OEM connected-car API, or partner integration
  programme; all known third-party Polestar integrations (Home Assistant, community Python clients) rely on reverse-engineering the unauthenticated customer app endpoints and are explicitly unsupported by Polestar.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polestar-cars.png
layout: provider
modified: '2026-05-25'
name: Polestar
nav: Providers
network: true
overview: 'Polestar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Electric Vehicles, Connected Vehicles, Premium Vehicles, and Sustainability.


  Polestar''s developer surface includes support, GitHub presence, YouTube channel, engineering blog, and 17 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.21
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polestar-cars/polestar-cars-2026-06-20T191852.png
security:
- kind: domain-security
  name: Polestar Domain Security
  slug: polestar-cars-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Polestar Vulnerability Disclosure
  slug: polestar-cars-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: polestar-cars
tags:
- Automotive
- Electric Vehicles
- Connected Vehicles
- Premium Vehicles
- Sustainability
- Battery Electric
- Performance Cars
- Google Automotive Services
- Volvo
- Geely
- Sweden
website: https://www.polestar.com
---
