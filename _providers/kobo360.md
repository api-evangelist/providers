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
  href: https://artifacts.apis.io/kobo360/security/kobo360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kobo360-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kobo360.com
- group: company
  title: ''
  type: About
  url: https://www.kobo360.com/about/
- group: other
  title: ''
  type: Services
  url: https://www.kobo360.com/services/
- group: other
  title: ''
  type: Shippers
  url: https://www.kobo360.com/shippers/
- group: company
  title: ''
  type: Partners
  url: https://www.kobo360.com/partners/
- group: company
  title: ''
  type: Careers
  url: https://www.kobo360.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.kobo360.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/kobo360
- group: company
  title: ''
  type: LinkedIn
  url: https://ng.linkedin.com/company/kobo360
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kobo360africa
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Kobo360Africa/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/kobo360_africa/
created: '2026-05-24'
description: Kobo360 is a Nigerian-founded, pan-African B2B digital freight marketplace and logistics technology platform headquartered in Lagos, with operations across Nigeria, Ghana, Kenya, Togo, Uganda, and other African countries. Founded in 2017 by Obi Ozor and Ife Oyedele II, Kobo360 operates an "Uber for trucks" long-haul logistics model that matches cargo owners and enterprise shippers with truck owners and drivers through a single digital ecosystem. The company runs the Global Logistics Operating System (G-LOS), an enterprise-grade logistics SaaS / digital freight forwarding platform that provides shipper dashboards, end-to-end shipment visibility, driver and truck ratings, embedded credit and working-capital products for carriers, and route and load optimization across the Kobo network of registered drivers and trucks. Kobo360 serves large FMCG, manufacturing, and commodities customers including Dangote, DHL, Honeywell, Olam, and Unilever, and has raised funding from investors
  such as Goldman Sachs, IFC, TLcom Capital, and Western Asset. Kobo360 does not publish a public developer API, SDK, or open developer portal; integrations with shippers and partners are delivered through enterprise onboarding rather than a self-service API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kobo360.png
layout: provider
modified: '2026-05-24'
name: Kobo360
nav: Providers
network: true
overview: 'Kobo360 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Trucking, Digital Freight Marketplace, and Supply Chain.


  Kobo360''s developer surface includes GitHub presence and 12 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kobo360 Domain Security
  slug: kobo360-domain-security
  summary_line: DMARC
slug: kobo360
tags:
- Logistics
- Freight
- Trucking
- Digital Freight Marketplace
- Supply Chain
- Transportation
- B2B Marketplace
- Long Haul
- Africa
- Nigeria
- Pan-African
- Fleet Management
- Shipper Platform
- Carrier Platform
- G-LOS
- Logistics SaaS
- Freight Visibility
- Embedded Finance
website: https://www.kobo360.com
---
