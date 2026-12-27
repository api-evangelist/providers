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
  type: Blog
  url: https://www.one-line.com/en/newsroom
- group: auth
  href: https://artifacts.apis.io/ocean-network-express/security/ocean-network-express-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocean-network-express-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.one-line.com
- group: other
  title: ''
  type: eCommerce
  url: https://ecomm.one-line.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.one-line.com
- group: other
  title: ''
  type: CargoTracking
  url: https://ecomm.one-line.com/one-ecom/manage-shipment/cargo-tracking
- group: other
  title: ''
  type: InstantQuote
  url: https://ecomm.one-line.com/one-ecom/quote/quotation
- group: other
  title: ''
  type: Schedules
  url: https://ecomm.one-line.com/one-ecom/schedule/by-port
- group: other
  title: ''
  type: VesselSchedule
  url: https://ecomm.one-line.com/one-ecom/schedule/vessel-schedule
- group: other
  title: ''
  type: ServiceMap
  url: https://www.one-line.com/en/standard-page/service-map
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/ocean-network-express/id1567358337
- group: company
  title: ''
  type: News
  url: https://www.one-line.com/en/news
- group: company
  title: ''
  type: About
  url: https://www.one-line.com/en/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://www.one-line.com/en/standard-page/contact-us
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ocean-network-express
- group: build
  title: ''
  type: GitHubLegacy
  url: https://github.com/OceanNetworkExpress
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ocean-network-express-pte-ltd-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ONE_LINE_Global
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OceanNetworkExpressPteLtd
created: '2026-05-25'
description: Ocean Network Express (ONE) is a Singapore-headquartered global container liner shipping company formed in 2017 through the integration of the container shipping businesses of three Japanese carriers — Nippon Yusen Kaisha (NYK), Mitsui O.S.K. Lines (MOL), and Kawasaki Kisen Kaisha (K-Line) — with commercial operations launching on 1 April 2018. Operating under the magenta "ONE" brand and the Standard Carrier Alpha Code ONEY, the company runs a fleet exceeding 2,200,000 TEU across 165+ weekly service loops calling at 244+ ports worldwide, making it one of the largest ocean container carriers globally. ONE participates in THE Alliance vessel sharing agreement and offers reefer, dangerous goods, out-of-gauge, and project cargo services alongside standard dry container moves. Its customer-facing digital surface centers on the ONE eCommerce platform (ecomm.one-line.com), which provides cargo tracking, instant quotation via ONE QUOTE (powered by Descartes Kontainers), spot booking,
  shipping instructions, electronic bill of lading, ePayment, and demurrage/detention inquiry. A partner-facing developer portal exists at developers.one-line.com alongside EDI integration channels, but ONE does not publish a fully open, self-service OpenAPI specification, public SDK, or open-source code at either the github.com/ocean-network-express or github.com/OceanNetworkExpress organizations (both exist with zero public repositories). Tracking, booking, and schedule integrations are most commonly accessed by shippers and BCOs through third-party aggregators (Vizion, Portcast, JSONCargo, Terminal49, Tradlinx) or via DCSA-conformant carrier APIs delivered under commercial agreement.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ocean-network-express.png
layout: provider
modified: '2026-10-06'
name: Ocean Network Express
nav: Providers
network: true
overview: 'Ocean Network Express is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ocean Shipping, Container Shipping, Liner Shipping, Logistics, and Supply Chain.


  Ocean Network Express'' developer surface includes engineering blog, product news, GitHub presence, YouTube channel, and 15 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
    - southeast-asia
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ocean-network-express/ocean-network-express-2026-06-20T190604.png
security:
- kind: domain-security
  name: Ocean Network Express Domain Security
  slug: ocean-network-express-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ocean-network-express
tags:
- Ocean Shipping
- Container Shipping
- Liner Shipping
- Logistics
- Supply Chain
- Maritime
- Freight
- Cargo Tracking
- Booking
- Bill of Lading
- eBL
- Vessel Schedules
- THE Alliance
- DCSA
- EDI
- Japan
- Singapore
website: https://www.one-line.com
---
