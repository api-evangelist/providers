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
- description: OAuth2 partner API for OLX Poland (olx.pl) that lets integrators manage classified adverts (list, create, update), read category attributes, and read delivery settings. Bearer-token authenticated; OLX
  name: OLX Poland Partner API
  slug: olx-poland-partner-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.olx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.olx.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.olx.pl/api/doc
- group: docs
  title: ''
  type: APIReference
  url: https://developer.olx.pl/api/doc
- group: auth
  href: https://artifacts.apis.io/olx/authentication/olx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/olx/well-known/olx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/olx-security.txt
- group: agent
  href: https://artifacts.apis.io/olx/well-known/olx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/olx/security/olx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/olx-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.olx.com.br/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/olx/security/olx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olx-domain-security.yml
- group: design
  href: https://artifacts.apis.io/olx/conventions/olx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/olx-conventions.yml
- group: agent
  href: https://artifacts.apis.io/olx/mcp/olx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/olx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/olx/llms/olx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olx-llms.txt
created: '2026-07-17'
description: OLX is a global online classifieds and marketplace operator, part of OLX Group (owned by Prosus / Naspers), running consumer buy-and-sell marketplaces across 30+ countries under 20+ brands including OLX Poland (olx.pl), OLX Brazil (olx.com.br), OLX Portugal, OLX Bulgaria and OLX Romania, spanning general classifieds, motors/autos, and real estate. OLX Poland publishes a public Partner API (OAuth2) that lets integrators and sellers manage adverts, categories/attributes, and delivery settings programmatically. Surfaced as a portfolio company of Bessemer Venture Partners and General Catalyst and enriched into the API Evangelist network.
image: https://www.olx.pl/app/static/media/olx-logo.svg
layout: provider
modified: '2026-07-20'
name: OLX
nav: Providers
network: true
overview: 'OLX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, Classifieds, and E-Commerce.


  OLX''s developer surface includes documentation, API reference, authentication, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olx/olx-2026-08-07T190129.png
security:
- kind: authentication
  name: OLX Authentication
  slug: olx-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OLX Domain Security
  slug: olx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OLX Vulnerability Disclosure
  slug: olx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: olx
tags:
- Company
- Consumer
- Marketplace
- Classifieds
- E-Commerce
- Automotive
- Real Estate
- Partner API
website: https://www.olx.com/
---
