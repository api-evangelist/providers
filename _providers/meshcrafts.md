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
  type: BlogRSS
  url: https://www.current.eco/resources/articles/rss.xml
- group: auth
  href: https://artifacts.apis.io/meshcrafts/security/meshcrafts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meshcrafts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://current.eco
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.current.eco/
- group: start
  title: ''
  type: Login
  url: https://portal.current.eco/
- group: operate
  title: ''
  type: Support
  url: https://www.current.eco/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.current.eco/en/support
- group: company
  title: ''
  type: Blog
  url: https://www.current.eco/resources/articles
- group: operate
  title: ''
  type: StatusPage
  url: https://status.current.eco/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.current.eco/en/company/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.current.eco/company/privacy-policy
- group: agent
  href: https://artifacts.apis.io/meshcrafts/well-known/meshcrafts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meshcrafts-well-known.yml
- group: agent
  href: https://artifacts.apis.io/meshcrafts/llms/meshcrafts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meshcrafts-llms.txt
- group: design
  href: https://artifacts.apis.io/meshcrafts/lifecycle/meshcrafts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meshcrafts-lifecycle.yml
created: '2026-07-17'
description: Meshcrafts, operating publicly as CURRENT (Current Eco AS, formerly Meshcrafts AS, of Oslo, Norway), is a charge point management system (CPMS) provider for electric vehicle (EV) charging infrastructure. Its cloud platform lets location owners and charge point operators manage EV charging points, handle payment and invoicing, apply smart energy management and load balancing, and offer white-label charging experiences to drivers. The platform is hardware-agnostic and OCPP (Open Charge Point Protocol) certified for OCPP 1.6 and OCPP 2.0.1, including Advanced Security, and advertises 99% uptime. Current was the first in the Nordics to reach OCPP 2.0.1 CORE and Advanced Security. The company is backed by 500 Global and surfaced in the API Evangelist network through that portfolio.
image: https://www.current.eco/hubfs/current-logo.svg
layout: provider
modified: '2026-10-06'
name: Meshcrafts
nav: Providers
network: true
overview: 'Meshcrafts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Charge Point Management, and OCPP.


  Meshcrafts'' developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meshcrafts/meshcrafts-2026-08-07T172632.png
security:
- kind: domain-security
  name: Meshcrafts Domain Security
  slug: meshcrafts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meshcrafts
tags:
- Company
- EV Charging
- Electric Vehicles
- Charge Point Management
- OCPP
- Energy
- Smart Charging
- Payments
- Nordic
- Sustainability
website: https://current.eco
---
