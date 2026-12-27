---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST APIs providing Australian property intelligence — address suggestion and matching, property and listing data, sold-transaction search (including point-and-radius queries), automated valuations (A
  name: PropTrack APIs
  slug: proptrack-apis
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/proptrack/security/proptrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proptrack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proptrack.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.proptrack.com.au/docs/apis/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.proptrack.com.au/docs/apis/home
- group: other
  title: ''
  type: ProductOverview
  url: https://www.proptrack.com.au/property-data/property-data-apis/
- group: operate
  title: ''
  type: Support
  url: https://www.proptrack.com.au/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://kmmfkblgkhnf.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/proptrack/well-known/proptrack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proptrack-security.txt
- group: agent
  href: https://artifacts.apis.io/proptrack/well-known/proptrack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proptrack-well-known.yml
- group: auth
  href: https://artifacts.apis.io/proptrack/security/proptrack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proptrack-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rea-group.com/security
- group: auth
  href: https://artifacts.apis.io/proptrack/authentication/proptrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proptrack-authentication.yml
- group: design
  href: https://artifacts.apis.io/proptrack/lifecycle/proptrack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proptrack-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/proptrack/llms/proptrack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proptrack-llms.txt
- group: other
  title: ''
  type: ParentOrganization
  url: https://www.rea-group.com/
created: '2026-07-24'
description: PropTrack is an Australian property data, analytics, and automated valuation business, part of REA Group. It supplies residential property data, an industry-leading AI-powered Automated Valuation Model (AVM), the PropTrack Home Price Index, and market insights drawn from more than a trillion property data points across some twelve million Australian residential properties. Its raw data is sourced from public records (State/Territory land titles offices, Valuers General, and Geoscape Australia) and proprietary sources including the realestate.com.au listing portal. PropTrack exposes this through a developer program of REST APIs — covering address suggestion and matching, property and listing data, sold-transaction search (including point-and-radius queries), automated valuations, and market metrics — documented on a hosted Stoplight developer portal and secured with OAuth 2.0. The APIs are aimed at banks, lenders, brokers, proptech platforms, and other enterprise customers integrating
  Australian property intelligence.
image: https://www.proptrack.com.au/wp-content/uploads/2021/10/proptrack_-_pos.png
layout: provider
modified: '2026-07-24'
name: PropTrack
nav: Providers
network: true
overview: 'PropTrack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Data, Real Estate, Automated Valuation, and Property Valuation.


  PropTrack''s developer surface includes documentation, support, authentication, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proptrack/proptrack-2026-07-27T125354.png
security:
- kind: authentication
  name: PropTrack Authentication
  slug: proptrack-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PropTrack Domain Security
  slug: proptrack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PropTrack Vulnerability Disclosure
  slug: proptrack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proptrack
tags:
- Company
- Property Data
- Real Estate
- Automated Valuation
- Property Valuation
- Australia
- Market Data
- Data & Analytics
- PropTech
website: https://www.proptrack.com.au/
---
