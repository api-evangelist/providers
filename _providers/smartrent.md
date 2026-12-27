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
  url: https://smartrent.com/news/
- group: company
  title: ''
  type: Website
  url: https://smartrent.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartrent
- group: auth
  href: https://artifacts.apis.io/smartrent/security/smartrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartrent-domain-security.yml
- group: build
  href: https://artifacts.apis.io/smartrent/packages/smartrent-packages.yml
  title: ''
  type: Packages
  url: packages/smartrent-packages.yml
- group: agent
  href: https://artifacts.apis.io/smartrent/well-known/smartrent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartrent-well-known.yml
created: '2026-07-17'
description: 'SmartRent, Inc. (NYSE: SMRT), founded in 2017 and headquartered in Scottsdale, Arizona, is a leading provider of smart home and smart property technology for the multifamily and single-family rental industries. Its platform pairs smart hardware — smart locks, thermostats, water/leak sensors, access control and hubs (Alloy, Fusion) — with cloud-based SaaS for property operators to manage connected devices at scale. Products span smart apartments, building and common-area access control, asset protection and leak monitoring, parking management, self-guided tours, Virtual Intercom (browser-based WebRTC entry), and community/resident WiFi. SmartRent exposes a partner-gated REST API and a Phoenix Sockets real-time API for integrations, but publishes no public developer portal or OpenAPI; API credentials are provisioned on request via api@smartrent.com. This profile was surfaced as a VC portfolio company and enriched by the API Evangelist pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartrent.png
layout: provider
modified: '2026-10-06'
name: SmartRent
nav: Providers
network: true
overview: 'SmartRent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, IoT, PropTech, and Property Management.


  SmartRent''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 8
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
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/smartrent/smartrent-2026-09-02T155930.png
security:
- kind: domain-security
  name: SmartRent Domain Security
  slug: smartrent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartrent
tags:
- Company
- Smart Home
- IoT
- PropTech
- Property Management
- Multifamily
- Access Control
- Real Estate
website: https://smartrent.com/
---
