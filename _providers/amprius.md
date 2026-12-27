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
  href: https://artifacts.apis.io/amprius/security/amprius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amprius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amprius.com
- group: other
  title: ''
  type: Solutions
  url: https://amprius.com/solutions/
- group: other
  title: ''
  type: Industries
  url: https://amprius.com/industries/
- group: other
  title: ''
  type: Manufacturing
  url: https://amprius.com/manufacturing/
- group: company
  title: ''
  type: Partnerships
  url: https://amprius.com/partnerships/
- group: other
  title: ''
  type: Technology
  url: https://amprius.com/technology/
- group: company
  title: ''
  type: News
  url: https://amprius.com/news/
- group: company
  title: ''
  type: Careers
  url: https://amprius.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://amprius.com/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.amprius.com
- group: other
  title: ''
  type: SECFilings
  url: https://ir.amprius.com/financials/sec-filings
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.amprius.com/news/news-releases
- group: other
  title: ''
  type: StockQuote
  url: https://ir.amprius.com/stock-data/quote-chart
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ampriusInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amprius-technologies
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ampriustechnologies
- group: company
  title: ''
  type: Blog
  url: https://amprius.com/feed/
created: '2026-05-24'
description: Amprius Technologies is a Fremont, California-based developer and manufacturer of high-energy density lithium-ion batteries built on a proprietary 100% silicon anode platform. Its flagship SiCore and SiMaxx cell families are marketed as among the industry's highest gravimetric and volumetric energy density rechargeable cells, enabling longer endurance, faster charging, and higher payload capacity than conventional graphite-anode chemistries. Amprius targets aviation and aerospace (high-altitude pseudo-satellites, unmanned aerial systems, electric vertical takeoff and landing aircraft), defense (US Army soldier-worn power, BAE Systems), light electric vehicles, robotics, and AI hardware. Public references include AALTO's Airbus-derived Zephyr HAPS programs, Prismatic's PHASA-35 stratospheric aircraft, Nokia Drone Networks, and Matternet drone delivery. The company runs pilot manufacturing and R&D in Fremont and is scaling a GWh-scale Brighton, Colorado plant alongside contract
  manufacturing partnerships in Asia. Amprius is publicly traded on the New York Stock Exchange under the ticker AMPX. It is certified to ISO 9001:2015 and AS9100:2016. Amprius sells cells, modules, and engineering services to OEMs and defense primes; it does not publish a developer API, SDK, or open-source battery telemetry interface, and has no public GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amprius.png
layout: provider
modified: '2026-05-24'
name: Amprius Technologies
nav: Providers
network: true
overview: 'Amprius Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Batteries, Lithium-Ion, Silicon Anode, Energy Density, and Energy Storage.


  Amprius Technologies'' developer surface includes product news, YouTube channel, engineering blog, and 15 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amprius/amprius-2026-06-20T171944.png
security:
- kind: domain-security
  name: Amprius Technologies Domain Security
  slug: amprius-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amprius
tags:
- Batteries
- Lithium-Ion
- Silicon Anode
- Energy Density
- Energy Storage
- Aviation
- Aerospace
- Defense
- Unmanned Aerial Systems
- High Altitude Pseudo Satellites
- Electric Vehicles
- Robotics
- Hardware
- Manufacturing
- Public Company
website: https://amprius.com
---
