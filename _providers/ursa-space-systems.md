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
  href: https://artifacts.apis.io/ursa-space-systems/security/ursa-space-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ursa-space-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ursaspace.com
- group: other
  title: ''
  type: Services
  url: https://ursaspace.com/#services
- group: other
  title: ''
  type: Platform
  url: https://ursaspace.com/#platform
- group: other
  title: ''
  type: Industries
  url: https://ursaspace.com/#industries
- group: other
  title: ''
  type: Reports
  url: https://ursaspace.com/#reports
- group: company
  title: ''
  type: AboutUs
  url: https://ursaspace.com/#why
- group: operate
  title: ''
  type: Contact
  url: https://ursaspace.com/#contact
- group: other
  title: ''
  type: Email
  url: mailto:info@ursaspace.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/UrsaSpace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ursa-space-systems/
created: '2026-05-24'
description: Ursa Space Systems is an Ithaca, New York-based geospatial intelligence company that turns commercial satellite data — primarily Synthetic Aperture Radar (SAR) imagery, combined with electro-optical, RF, AIS, and other ground-truth feeds — into decision-ready insight reports. The company operates a GeoAI platform branded "From pixels to insights" that fuses 90+ geospatial data sources and ingests imagery from a global network of commercial SAR and EO satellite operators, then applies in-house remote-sensing, data science, and GIS expertise to deliver answers about what is happening on the ground at specific places and times. Ursa Space serves U.S. Government customers — including U.S. Space Force Space Systems Command (SSC) under INDOPACOM, AFRICOM, and SOUTHCOM, the National Geospatial-Intelligence Agency (NGA) under the Luno A and Luno B delivery orders, the Defense Innovation Unit (DIU), and humanitarian-aid agencies — as well as commercial enterprise customers in energy,
  commodities, supply chain, maritime, and insurance. Reporting domains span security and defense (border monitoring, military activity, maritime, dark-vessel and ship-to-ship transfer detection, airstrip monitoring), environmental and disaster response (deforestation, earthquakes, flooding, wildfires), and infrastructure and industry monitoring (construction, mining, oil and gas supply chain, power generation, space situational awareness). The platform is currently in beta and Ursa Space does not operate a public developer portal, OpenAPI reference, SDK, or self-service signup; engagement is sales-led through contact@ursaspace.com and tailored to government and enterprise contracts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ursa-space-systems.png
layout: provider
modified: '2026-05-24'
name: Ursa Space Systems
nav: Providers
network: true
overview: Ursa Space Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial Intelligence, GEOINT, Satellite Imagery, Synthetic Aperture Radar, and SAR.
random_paper: 9
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/ursa-space-systems/ursa-space-systems-2026-06-20T200534.png
security:
- kind: domain-security
  name: Ursa Space Systems Domain Security
  slug: ursa-space-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ursa-space-systems
tags:
- Geospatial Intelligence
- GEOINT
- Satellite Imagery
- Synthetic Aperture Radar
- SAR
- Earth Observation
- Remote Sensing
- GeoAI
- Data Fusion
- Maritime Domain Awareness
- Dark Vessel Detection
- Defense
- National Security
- Disaster Response
- Supply Chain Intelligence
- Commodities
- Space Situational Awareness
website: https://ursaspace.com
---
