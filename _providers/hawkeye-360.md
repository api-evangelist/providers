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
  url: https://www.he360.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/hawkeye-360/security/hawkeye-360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawkeye-360-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.he360.com
- group: other
  title: ''
  type: Products
  url: https://www.he360.com/products/
- group: other
  title: ''
  type: MissionSpace
  url: https://www.he360.com/products/mission-space/
- group: other
  title: ''
  type: RFGeo
  url: https://www.he360.com/products/rfgeo/
- group: other
  title: ''
  type: Solutions
  url: https://www.he360.com/solutions/
- group: other
  title: ''
  type: Constellation
  url: https://www.he360.com/our-constellation/
- group: company
  title: ''
  type: About
  url: https://www.he360.com/about-us/
- group: company
  title: ''
  type: News
  url: https://www.he360.com/news/
- group: company
  title: ''
  type: Careers
  url: https://hawkeye360.applicantstack.com/x/openings
- group: operate
  title: ''
  type: Contact
  url: https://www.he360.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hawkeye-360
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hawkeye_360
created: '2026-05-24'
description: HawkEye 360 is a Herndon, Virginia-based radio frequency (RF) data analytics and geospatial intelligence company that operates the first commercial satellite constellation purpose-built to identify, process, and geolocate a broad range of RF signals from space. Founded in 2015 by Chris DeMay, Charles Clancy, and Bob McGwier, the company flies clusters of three small satellites in formation that use time- and frequency-difference-of-arrival triangulation to pinpoint emitters across VHF through Ku-band. As of 2025, HawkEye 360 has placed 36 Hawk satellites on orbit across 12 operational clusters. Its core products include RFGeo (the underlying RF signal mapping and geolocation data product), RFIQ (its RF intelligence data product recently selected by NASA Commercial LEO programs), and Mission Space, a web-based RF geospatial intelligence analysis platform. The company also offers a Regional Awareness Subscription (RAS) service providing persistent monitoring of high-interest regions
  such as the Mediterranean, South China Sea, and the Korean Peninsula. In December 2023 HawkEye 360 acquired Maxar Intelligence's RF Solutions business (formerly Aurora Insight), expanding its spectrum-mapping capabilities. Customers are concentrated in defense, intelligence, national security, and maritime domain awareness — including the US Government, allied partners, and foreign military sales (a 2025 FMS to India was approved by the Defense Security Cooperation Agency). HawkEye 360 has filed an S-1 with the SEC for a proposed IPO. There is no public, self-service developer API, SDK, or open-source release; data access is delivered through gated commercial and government contracts via the Mission Space platform and a customer-facing API for ordering and integration of RF analytics into customer systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hawkeye-360.png
layout: provider
modified: '2026-10-06'
name: HawkEye 360
nav: Providers
network: true
overview: 'HawkEye 360 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include RF Geolocation, Radio Frequency Intelligence, Signals Intelligence, Geospatial Intelligence, and Satellite.


  HawkEye 360''s developer surface includes engineering blog, product news, and 12 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.4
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
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hawkeye-360/hawkeye-360-2026-06-20T182541.png
security:
- kind: domain-security
  name: HawkEye 360 Domain Security
  slug: hawkeye-360-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hawkeye-360
tags:
- RF Geolocation
- Radio Frequency Intelligence
- Signals Intelligence
- Geospatial Intelligence
- Satellite
- Smallsat Constellation
- Space
- Maritime Domain Awareness
- Defense
- Intelligence
- National Security
- Spectrum Monitoring
- RFGeo
- RFIQ
- Mission Space
website: https://www.he360.com
---
