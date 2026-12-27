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
  href: https://artifacts.apis.io/trella/security/trella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trella-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trella.app
- group: other
  title: ''
  type: Shippers
  url: https://www.trella.app/shippers/eg
- group: other
  title: ''
  type: Carriers
  url: https://www.trella.app/carriers
- group: company
  title: ''
  type: Careers
  url: https://www.trella.app/careers
- group: other
  title: ''
  type: ESG
  url: https://www.trella.app/esg
- group: company
  title: ''
  type: Blog
  url: https://blog.trella.app
- group: operate
  title: ''
  type: Contact
  url: https://www.trella.app/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/trella-app
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AppTrella
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trellaapp
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/trellaapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/trella.app
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/trella
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/trella
created: '2026-05-24'
description: Trella is a Cairo-headquartered B2B trucking marketplace and digital freight platform that connects shippers with carriers across the Middle East, North Africa, and Pakistan (MENA-P). Founded in 2019 by Omar Hagrass, Ali El Atrash, and Pierre Saad and backed by Y Combinator, Trella runs a digital load marketplace, a carrier mobile app, and a shipper web dashboard that together replace the traditional broker-driven, paper-based long-haul trucking workflow. Core platform services include load posting and carrier matching, instant quoting, GPS tracking and live shipment visibility, electronic proof of delivery (ePODs), load insurance, a control-tower operations layer for carrier quality and performance, and integrated payments and invoicing between shippers and carriers. The network spans 30,000+ carriers and operates from major freight hubs including Cairo, Alexandria, Port Said, Damietta, Sokhna, Jeddah, Dammam, Riyadh, and Dubai, serving industries such as FMCG, construction,
  manufacturing, agriculture, mining, e-commerce, retail, electronics, ceramics, and freight forwarding. Trella's revenue model is marketplace take-rate and value-added logistics services; there is no public developer API, SDK, OpenAPI specification, webhooks catalog, or open-source platform release for the Trella marketplace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trella.png
layout: provider
modified: '2026-05-24'
name: Trella
nav: Providers
network: true
overview: 'Trella is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trucking, Freight, Logistics, Digital Freight Marketplace, and B2B Marketplace.


  Trella''s developer surface includes engineering blog, GitHub presence, and 13 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.99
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - pakistan
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - india-south-asia
    - mena
    - middle-east
    - north-africa
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trella/trella-2026-06-20T195648.png
security:
- kind: domain-security
  name: Trella Domain Security
  slug: trella-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trella
tags:
- Trucking
- Freight
- Logistics
- Digital Freight Marketplace
- B2B Marketplace
- Shippers
- Carrier
- Supply Chain
- GPS Tracking
- Electronic Proof Of Delivery
- MENA
- Egypt
- Saudi Arabia
- United Arab Emirates
- Pakistan
website: https://www.trella.app
---
