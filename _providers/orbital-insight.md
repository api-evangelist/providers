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
  href: https://artifacts.apis.io/orbital-insight/security/orbital-insight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbital-insight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitalinsight.com
- group: other
  title: ''
  type: Successor
  url: https://www.privateer.com
- group: auth
  title: ''
  type: TerraScope
  url: https://www.privateer.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://spacenews.com/acquires-orbital-insight/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Orbital_Insight
- group: build
  title: ''
  type: GitHub
  url: https://github.com/orbitalinsight
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orbital-insight
- group: company
  title: ''
  type: CrunchBase
  url: https://www.crunchbase.com/organization/orbital-insight
created: '2026-05-24'
description: Orbital Insight was a Palo Alto, California geospatial analytics company founded in 2013 by James Crawford (formerly Bell Labs, Google Books, and NASA's Mars rover program). The company applied computer vision and machine learning to satellite imagery, aerial photography, AIS vessel signals, and IoT/mobile location data to produce intelligence on supply chains, global commodities (notably oil storage via its Global Geospatial Crude Index), geopolitical events, demographics, retail foot traffic, disaster damage, and national-security questions. Its flagship product was the GO platform (later rebranded TerraScope), a self-service geospatial intelligence platform layering proprietary models over commercial satellite imagery from partners including DigitalGlobe, Airbus, Planet Labs, and e-GEOS. Orbital Insight raised funding from In-Q-Tel, GV (Google Ventures), Sequoia Capital, CME Ventures, and others, and acquired Boston-based FeatureX in 2018. After a period of financial distress
  in 2023, Orbital Insight was acquired by Privateer (co-founded by Apple's Steve Wozniak and Alex Fielding) on May 6, 2024. Following the acquisition, the standalone orbitalinsight.com brand was wound down and the TerraScope platform is now offered by Privateer alongside its Wayfinder space-domain-awareness data engine, fused into Privateer's "Elements" all-domain data platform. As of 2026 there is no public self-service Orbital Insight developer API, SDK, or open-source release; the orbitalinsight GitHub organization has only two archived repositories (a region-aggregation reference and a fork of tileserver-gl) and no current developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orbital-insight.png
layout: provider
modified: '2026-05-24'
name: Orbital Insight
nav: Providers
network: true
overview: 'Orbital Insight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial, Geospatial Analytics, Satellite Imagery, Earth Observation, and Remote Sensing.


  Orbital Insight''s developer surface includes GitHub presence and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 13.2
      score: 2.6
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/orbital-insight/orbital-insight-2026-06-20T191159.png
security:
- kind: domain-security
  name: Orbital Insight Domain Security
  slug: orbital-insight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbital-insight
tags:
- Geospatial
- Geospatial Analytics
- Satellite Imagery
- Earth Observation
- Remote Sensing
- Computer Vision
- Machine Learning
- Artificial Intelligence
- Supply Chain
- Commodities
- Oil and Gas
- Defense and Intelligence
- National Security
- Maritime
- AIS
- IoT Location
- Acquired
- Privateer
- TerraScope
website: https://orbitalinsight.com
---
