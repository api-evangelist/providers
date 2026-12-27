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
  href: https://artifacts.apis.io/aurora-innovation/security/aurora-innovation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aurora-innovation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aurora-innovation/security/aurora-innovation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurora-innovation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aurora.tech
- group: company
  title: ''
  type: AboutUs
  url: https://aurora.tech/company
- group: company
  title: ''
  type: Newsroom
  url: https://aurora.tech/newsroom
- group: company
  title: ''
  type: Blog
  url: https://aurora.tech/blog
- group: other
  title: ''
  type: Safety
  url: https://aurora.tech/safety
- group: other
  title: ''
  type: Capabilities
  url: https://aurora.tech/capabilities
- group: other
  title: ''
  type: AuroraDriver
  url: https://aurora.tech/aurora-driver
- group: other
  title: ''
  type: AuroraHorizon
  url: https://aurora.tech/aurora-horizon
- group: other
  title: ''
  type: AuroraConnect
  url: https://aurora.tech/aurora-connect
- group: company
  title: ''
  type: Partners
  url: https://aurora.tech/partners
- group: company
  title: ''
  type: Careers
  url: https://aurora.tech/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.aurora.tech
- group: other
  title: ''
  type: SECFilings
  url: https://ir.aurora.tech/financials/sec-filings
- group: operate
  title: ''
  type: Contact
  url: https://aurora.tech/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aurora-innovation
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/aurora_inno
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@aurora_inno
created: '2026-05-23'
description: Aurora Innovation is a Pittsburgh-headquartered autonomous-vehicle company publicly traded on NASDAQ as AUR. Its core product is the Aurora Driver, a self-driving system designed as a single platform deployable across vehicle classes - first commercialized in long-haul Class 8 trucking through Aurora Horizon, with Aurora Connect intended for ride-hailing applications. The Aurora Driver is integrated into the Volvo VNL Autonomous and PACCAR Peterbilt 579/Kenworth T680 trucks, uses Aurora's proprietary FirstLight FMCW lidar with 450+ metre range, and benefits from a NVIDIA-powered compute platform and Continental hardware partnership. Aurora launched commercial driverless freight operations in Texas in 2025 between Fort Worth, El Paso, Dallas, and Houston, with freight customers including Werner, Hirschbach, Uber Freight, FedEx, Schneider, Ryder, and Toyota Motor North America. Aurora does not publish a public developer API; the public surface is product, safety, and investor
  material.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aurora-innovation.png
layout: provider
modified: '2026-05-23'
name: Aurora Innovation
nav: Providers
network: true
overview: 'Aurora Innovation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Autonomous Trucking, Self-Driving, Freight, and LiDAR.


  Aurora Innovation''s developer surface includes engineering blog, YouTube channel, and 17 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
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
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurora-innovation/aurora-innovation-2026-07-25T201752.png
security:
- kind: domain-security
  name: Aurora Innovation Domain Security
  slug: aurora-innovation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aurora Innovation Vulnerability Disclosure
  slug: aurora-innovation-vulnerability-disclosure
  summary_line: no policy recorded
slug: aurora-innovation
tags:
- Autonomous Vehicles
- Autonomous Trucking
- Self-Driving
- Freight
- LiDAR
- FMCW
- NASDAQ
- Aurora Driver
website: https://aurora.tech
---
