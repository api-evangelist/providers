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
  href: https://artifacts.apis.io/atlas-air-worldwide-holdings/security/atlas-air-worldwide-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-air-worldwide-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlasairworldwide.com
- group: start
  title: Atlas Air Operating Site
  type: Portal
  url: https://www.atlasair.com
- group: start
  title: Polar Air Cargo
  type: Portal
  url: https://www.polaraircargo.com
- group: start
  title: Polar Air Cargo Shipment Tracking
  type: Console
  url: https://www.polaraircargo.com
- group: start
  title: Atlas Air Special Loads Request
  type: Console
  url: https://specialloads.atlasair.com
- group: company
  title: Tailwinds — Atlas Air Worldwide Blog
  type: Blog
  url: https://www.atlasairworldwide.com/tailwinds-atlas-air-worldwide-blog/
- group: operate
  title: Atlas Air Worldwide Press Releases
  type: ChangeLog
  url: https://www.atlasairworldwide.com/newsroom/press-releases/
- group: other
  title: Notable Customers
  type: Customers
  url: https://www.atlasair.com/customers/
- group: operate
  title: Sales & Commercial Contact
  type: Contact
  url: https://www.atlasair.com/contact-us/key-contacts/
- group: operate
  title: Headquarters
  type: Contact
  url: https://www.atlasair.com/contact-us/locations/
- group: other
  title: Regional Offices
  type: Regions
  url: https://www.atlasair.com/contact-us/locations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atlas-air-worldwide
- group: build
  title: Atlas Air Data Platform
  type: GitHubOrganization
  url: https://github.com/Atlas-Air-Data-Platform
- group: company
  title: Ownership (Post-Take-Private)
  type: Partners
  url: https://www.atlasairworldwide.com
created: '2026-05-22'
description: 'Atlas Air Worldwide Holdings is a global airfreight, charter, and aircraft leasing group headquartered in Purchase, New York and operating across more than 80 countries and 330+ airports. The holding company positions itself as the "Leader in Aviation Outsourcing" and runs three operating businesses: Atlas Air (ACMI, CMI, charter, and military/government cargo and passenger operations on Boeing 747-400F, 747-8F, 777F, 767, and 737-800BCF freighters), Polar Air Cargo (scheduled airport-to-airport cargo network, historically a joint venture with DHL), and Titan Aviation Leasing (commercial aircraft acquisition, leasing, and sale-leaseback services). Atlas is the largest operator of the Boeing 747 freighter, the Dreamlifter operator for Boeing, and one of the principal lift providers for Amazon Air''s middle-mile network. In August 2022 a consortium led by Apollo Global Management with J.F. Lehman & Company and Hill City Capital agreed to take the company private in an all-cash
  transaction valued at approximately US$5.2 billion; the deal closed in March 2023, delisting the company (formerly Nasdaq: AAWW). As a freight carrier the group does not publish a public developer portal or open APIs — integrations with shippers, forwarders, and customers are delivered through private B2B channels (EDI, Cargo-IMP/XML messaging, airwaybill tracking on polaraircargo.com, and account-managed connectivity). A "Track Shipment" tool and a Special Loads request form (specialloads.atlasair.com) are the principal self-service surfaces; an internal-facing GitHub organization (Atlas-Air-Data-Platform) exists but publishes no public repos.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlas-air-worldwide-holdings.png
layout: provider
modified: '2026-05-22'
name: Atlas Air Worldwide Holdings
nav: Providers
network: true
overview: 'Atlas Air Worldwide Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ACMI, Air Cargo, Aircraft Leasing, Air Freight, and Airlines.


  Atlas Air Worldwide Holdings'' developer surface includes developer portal, developer console, engineering blog, changelog, and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-air-worldwide-holdings/atlas-air-worldwide-holdings-2026-06-20T172523.png
security:
- kind: domain-security
  name: Atlas Air Worldwide Holdings Domain Security
  slug: atlas-air-worldwide-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atlas-air-worldwide-holdings
tags:
- ACMI
- Air Cargo
- Aircraft Leasing
- Air Freight
- Airlines
- Aviation
- Charter
- CMI
- Dry Leasing
- Freight
- Freighter Operations
- Logistics
- Military Charter
- Scheduled Cargo
- Supply Chain
website: https://www.atlasairworldwide.com
---
