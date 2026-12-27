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
  href: https://artifacts.apis.io/muon-space/security/muon-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muon-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.muonspace.com
- group: other
  title: ''
  type: Product
  url: https://www.muonspace.com/constellation-stack
- group: other
  title: ''
  type: Methodology
  url: https://www.muonspace.com/methodology
- group: other
  title: ''
  type: Customers
  url: https://www.muonspace.com/customers
- group: other
  title: ''
  type: RemoteSensing
  url: https://www.muonspace.com/remote-sensing
- group: other
  title: ''
  type: FireSat
  url: https://www.muonspace.com/press/muon-space-and-earth-fire-alliance-unveil-firesat-constellation-a-revolutionary-space-mission-to-transform-global-wildfire-response
- group: other
  title: ''
  type: EarthFireAlliance
  url: https://earthfirealliance.org
- group: company
  title: ''
  type: About
  url: https://www.muonspace.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.muonspace.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.muonspace.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.muonspace.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/muon-space
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/muon-space
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MuonSpaceInc
- group: company
  title: ''
  type: Blog
  url: https://www.muonspace.com/newsroom
created: '2026-05-24'
description: Muon Space is a Mountain View, California-based end-to-end space systems company that designs, builds, and operates mission-optimized satellite constellations to deliver Earth Intelligence and enable real-time compute and decision-making in space. Founded in 2021 by veterans of Skybox, NASA, and SpaceX, the company's core product is Muon Halo, an integrated technology stack composed of MuSim (constellation simulation and digital twin), MuOS (IP-based software-defined network middleware connecting space, ground, and cloud), MuCore (software-configurable instrument core), Condor (modular Condor-M and Condor-XL spacecraft platforms), and MuDash (cloud-based tasking, scheduling, and operations dashboard). Muon Space's flagship public mission is FireSat, a purpose-built wildfire detection and monitoring constellation developed with the Earth Fire Alliance, Google Research, and the Gordon & Betty Moore Foundation; FireSat carries a high-dynamic-range multispectral IR instrument capable
  of detecting 5x5 meter fires across a 1,500 km swath with a 50 m nadir ground sample distance, with revisit times targeted to twenty minutes once the full constellation is operational. The Protoflight satellite produced its first-light imagery in June 2025, with the first block of three additional satellites launching in 2026 and full operational capacity targeted for 2030. Other Muon Space missions support the U.S. Air Force and U.S. Space Force for next-generation weather monitoring, Hydrosat for thermal geospatial intelligence in climate and agriculture, and global security applications including missile-defense architecture. Muon Space's revenue model is mission contracting, spacecraft and constellation delivery, and hosted data services; there is no public developer API, SDK, or open-source release of the Halo platform or FireSat data feed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/muon-space.png
layout: provider
modified: '2026-05-24'
name: Muon Space
nav: Providers
network: true
overview: 'Muon Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Earth Observation, Satellite Constellations, Remote Sensing, and Wildfire Detection.


  Muon Space''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.31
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/muon-space/muon-space-2026-06-20T185858.png
security:
- kind: domain-security
  name: Muon Space Domain Security
  slug: muon-space-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: muon-space
tags:
- Space
- Earth Observation
- Satellite Constellations
- Remote Sensing
- Wildfire Detection
- Fire Sat
- Halo Platform
- Infrared Imaging
- Earth-Intelligence
- Climate
- Defense
- Aerospace
website: https://www.muonspace.com
---
