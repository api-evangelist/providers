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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/civilmaps/cm-hal/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/civilmaps/cm-hal/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/civil-maps/security/civil-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/civil-maps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://civilmaps.com/
- group: company
  title: ''
  type: About
  url: https://civilmaps.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://civilmaps.com/category/updates/
- group: other
  title: ''
  type: WhitePapers
  url: https://civilmaps.com/category/white-papers/
- group: operate
  title: ''
  type: Contact
  url: https://civilmaps.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/civilmaps
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/civilmaps/cm-hal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/civil-maps/
- group: other
  title: ''
  type: Medium
  url: https://medium.com/@CivilMaps
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/civil-maps
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/civil-maps_stock/
- group: other
  title: ''
  type: Acquirer
  url: https://www.luminartech.com/
- group: agent
  href: https://artifacts.apis.io/civil-maps/llms/civil-maps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/civil-maps-llms.txt
- group: build
  href: https://artifacts.apis.io/civil-maps/packages/civil-maps-packages.yml
  title: ''
  type: Packages
  url: packages/civil-maps-packages.yml
- group: design
  href: https://artifacts.apis.io/civil-maps/conformance/civil-maps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/civil-maps-conformance.yml
coverage:
  checked: '2026-08-09'
  detail: Civil Maps was acquired by Luminar Technologies in mid-2022 and folded into Luminar's Sentinel platform, and civilmaps.com is now a frozen four-page marketing archive stamped "Copyright 2019" whose Cloudflare origin soft-404s every probe - /openapi.json, /llms.txt, /graphql, /developers and every /.well-known/ path all return HTTP 200 carrying the identical 7,082-byte homepage shell.
  evidence:
  - status: 200
    url: https://civilmaps.com/
  - status: 200
    url: https://civilmaps.com/openapi.json
  - status: 200
    url: https://civilmaps.com/.well-known/agent-card.json
  - status: 200
    url: https://civilmaps.com/zzz-no-such-path-9f3a
  - status: 0
    url: https://api.civilmaps.com/
  reason: defunct
  state: none
created: '2026-08-09'
description: 'Civil Maps was a San Francisco autonomous-vehicle mapping company founded in 2015 by Sravan Puttagunta and Scott Harvey, with Fabien Chraim and Anuj Gupta on the founding team. It built AI software that turned vehicle LiDAR and camera data into machine-readable HD 3D maps and delivered real-time six-degrees-of-freedom localization at 15-20 cm absolute accuracy, crowdsourcing map updates from production fleets rather than from dedicated survey vehicles, and packaged that as the Atlas DevKit and Atlas Lite DevKit car-mounted units. It raised roughly USD 17 million across four rounds, including a USD 6.6 million seed led by Motus Ventures with Ford Motor Company, Wicklow Capital, StartX and AME Cloud Ventures, and was acquired by Luminar Technologies in mid-2022 - an acquisition Luminar announced at CES in January 2023 and folded into its Sentinel platform. Civil Maps no longer operates as an independent business: civilmaps.com is a frozen four-page marketing archive stamped "Copyright
  2019" with no developer section, it publishes no developer portal, no API documentation and no machine-readable API contract, and its 2015-era GitHub organization holds five C++ repositories last pushed between 2017 and 2020.'
image: https://avatars.githubusercontent.com/u/15333110?v=4
layout: provider
modified: '2026-08-09'
name: Civil Maps
nav: Providers
network: true
overview: 'Civil Maps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, HD Mapping, Localization, and LiDAR.


  Civil Maps'' developer surface includes engineering blog and 17 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: base
      contribution: -0.59
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 9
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 3.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/civil-maps/civil-maps-2026-09-02T145050.png
security:
- kind: domain-security
  name: Civil Maps Domain Security
  slug: civil-maps-domain-security
  summary_line: TLSv1.3
slug: civil-maps
tags:
- Company
- Autonomous Vehicles
- HD Mapping
- Localization
- LiDAR
- Point Cloud
- Geospatial
- Automotive
- Machine Learning
- Acquired
- United States
website: https://civilmaps.com/
---
