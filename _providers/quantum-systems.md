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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/quantum-systems/security/quantum-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantum-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantum-systems.com
- group: company
  title: ''
  type: WebsiteUS
  url: https://quantum-systems.com/us/
- group: company
  title: ''
  type: WebsiteAU
  url: https://quantum-systems.com/au/
- group: other
  title: ''
  type: TrinityPro
  url: https://quantum-systems.com/us/trinity-pro/
- group: other
  title: ''
  type: Vector
  url: https://quantum-systems.com/vector/
- group: other
  title: ''
  type: Reliant
  url: https://quantum-systems.com/us/reliant/
- group: other
  title: ''
  type: QBase3D
  url: https://quantum-systems.com/qbase-3d/
- group: company
  title: ''
  type: Blog
  url: https://quantum-systems.com/blog/
- group: company
  title: ''
  type: News
  url: https://quantum-systems.com/news/
- group: company
  title: ''
  type: Careers
  url: https://quantum-systems.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://quantum-systems.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantum-systems-gmbh
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@quantum-systems
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/QuantumSystems_
created: '2026-05-24'
description: Quantum-Systems GmbH is a Gilching/Munich, Germany-based dual-use drone manufacturer founded in 2015 by former Bundeswehr helicopter pilot Florian Seibel. The company designs, builds, and operates small electric vertical take-off and landing (eVTOL) fixed-wing unmanned aircraft systems (UAS) for reconnaissance, intelligence, surveillance, target acquisition (RSTA), surveying, and mapping. Its flagship platforms include the Trinity Pro (mapping/surveying VTOL with up to 90-minute endurance), the Vector tactical reconnaissance drone (the de facto main small UAS supplier to the German Bundeswehr and, with 619+ systems delivered as of April 2025, one of the most-used Western reconnaissance drones in Ukraine), the Reliant long-range Group 2 ISR/RSTA platform built for the U.S. market with 10+ hours endurance and hot-swappable MOD-compliant payload bays (EO/IR, SIGINT, EW, CRPA), and the Ukraine-manufactured Sparta drone carrier that delivers two FPV drones to a 200 km combat radius.
  All platforms are operated through QBase 3D, Quantum-Systems' proprietary Windows-based mission planning, control, and post-processing software with integrated ESRI terrain data and direct export to Pix4D, Agisoft, Propeller, and Trimble Business Center. The Vector tactical line is built on Auterion's flight stack. Backed by HV Capital, DTCP, Thiel Capital, Project A, Airbus Ventures, and Omnes Capital, the company reached unicorn status in May 2025 as "Europe's first dual-use unicorn." Quantum-Systems supplies the militaries of Germany, the United States, Ukraine, Australia, the Netherlands, New Zealand, Romania, and Spain. There is no public developer API, REST endpoint, SDK, or open-source release for QBase 3D or any Quantum-Systems platform; integration with Pix4D/Agisoft/Propeller/Trimble is via standard photogrammetry file exchange (GeoTIFF, RAW imagery, flight logs), not a programmable API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantum-systems.png
layout: provider
modified: '2026-05-24'
name: Quantum Systems
nav: Providers
network: true
overview: 'Quantum Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drones, UAV, UAS, eVTOL, and Fixed Wing.


  Quantum Systems'' developer surface includes engineering blog, product news, YouTube channel, and 12 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/quantum-systems/quantum-systems-2026-06-20T192416.png
security:
- kind: domain-security
  name: Quantum Systems Domain Security
  slug: quantum-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantum-systems
tags:
- Drones
- UAV
- UAS
- eVTOL
- Fixed Wing
- Reconnaissance
- ISR
- RSTA
- Surveillance
- Mapping
- Surveying
- Defense
- Dual Use
- Military
- Bundeswehr
- Ukraine
- Vectors
- Trinity Pro
- Reliant
- Sparta
- QBase 3D
- Mission Planning
- Photogrammetry
- Aerospace
- Hardware
website: https://quantum-systems.com
---
