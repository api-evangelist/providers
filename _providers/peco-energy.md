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
api_count: 1
apis:
- description: Shared Exelon Utilities backend (eudapi.peco.com) referenced by the PECO web portal's runtime configuration at https://www.peco.com/api/GetConfig (which exposes baseUrl, contentApiBaseUrl, euApiUrl, A
  name: Exelon Utilities Content API (Internal)
  slug: eudapi-content-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.peco.com/blog/
- group: auth
  href: https://artifacts.apis.io/peco-energy/security/peco-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peco-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peco.com
- group: start
  title: ''
  type: Customer Portal
  url: https://secure.peco.com/MyAccount
- group: other
  title: ''
  type: My Data Energy Usage
  url: https://secure.peco.com/MyAccount/MyService/Pages/MyDataMyUsage.aspx
- group: other
  title: ''
  type: Outage Map
  url: https://www.peco.com/SafetyCommunity/EmergencyPreparedness/PoweroutageMap
- group: other
  title: ''
  type: Smart Meters
  url: https://www.peco.com/SmartIdeas/Pages/SmartMeters.aspx
- group: other
  title: ''
  type: Smart Ideas Programs
  url: https://www.peco.com/SmartIdeas
- group: other
  title: ''
  type: Rates and Fees
  url: https://www.peco.com/CustomerService/RatesandFees
- group: other
  title: ''
  type: Assistance Programs
  url: https://www.peco.com/CustomerService/AssistancePrograms
- group: other
  title: ''
  type: Business Solutions
  url: https://www.peco.com/Business/SmartBusinessSolutions
- group: other
  title: ''
  type: iOS App
  url: https://apps.apple.com/us/app/peco/id1274171957
- group: other
  title: ''
  type: Android App
  url: https://play.google.com/store/apps/details?id=com.exelon.mobile.peco
- group: company
  title: ''
  type: Newsroom
  url: https://www.peco.com/AboutUs/Pages/Newsroom.aspx
- group: other
  title: ''
  type: ParentCompany
  url: https://www.exeloncorp.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/PECO_Energy_Company
created: '2026-05-23'
description: 'PECO Energy Company is the largest electric and natural gas utility in Pennsylvania, serving roughly 1.7 million electric and 553,000 natural gas customers across a 2,100-square-mile service territory in southeastern Pennsylvania. Headquartered in Philadelphia and a wholly owned subsidiary of Exelon Corporation, PECO operates a regulated transmission and distribution business that includes a fully deployed smart-meter network, an LNG storage facility in West Conshohocken, and a portfolio of energy-efficiency, demand response, and assistance programs marketed under the Smart Ideas brand. PECO does not publish a public developer portal or general-purpose API: its digital surface is delivered through the PECO web portal (peco.com / secure.peco.com), iOS and Android mobile apps, and an internal Exelon Utilities content / configuration API (eudapi.peco.com) that is not documented for third-party use. Customer-authorized programmatic access to interval energy usage is available through
  the customer-facing My Data / Energy Usage tools and, where supported via the Pennsylvania PUC EDI / data access framework, through third-party data aggregators (UtilityAPI, Arcadia, etc.) using customer credentials.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peco-energy.png
layout: provider
modified: '2026-10-06'
name: PECO Energy
nav: Providers
network: true
overview: 'PECO Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Electric, Energy, Exelon, Mobile App, and Natural Gas.


  PECO Energy''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peco-energy/peco-energy-2026-06-20T191527.png
security:
- kind: domain-security
  name: PECO Energy Domain Security
  slug: peco-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peco-energy
tags:
- Electric
- Energy
- Exelon
- Mobile App
- Natural Gas
- Pennsylvania
- Smart Meter
- Utility
website: https://www.peco.com
---
