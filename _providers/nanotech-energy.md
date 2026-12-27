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
  href: https://artifacts.apis.io/nanotech-energy/security/nanotech-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanotech-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanotechenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://nanotechenergy.com/about-us/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nanotechenergy.com/about-us/blog/feed
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanotechenergy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanotechenergy.com/privacy-policy/
- group: company
  title: ''
  type: Press
  url: https://nanotechenergy.com/about-us/press-release/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/nanotech-energy_stock/
- group: commercial
  href: https://artifacts.apis.io/nanotech-energy/terms/nanotech-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nanotech-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nanotech-energy/privacy/nanotech-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanotech-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanotech-energy/eligibility/nanotech-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanotech-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nanotech-energy/data-license/nanotech-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nanotech-energy-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: Nanotech Energy sells graphene powders, pastes, inks and battery cells as physical goods; its WordPress marketing site has no developer section and no api., developer. or docs. subdomain resolves in DNS at all.
  evidence:
  - status: 404
    url: https://nanotechenergy.com/developers
  - status: 404
    url: https://nanotechenergy.com/openapi.json
  - status: 404
    url: https://nanotechenergy.com/graphql
  - status: 404
    url: https://nanotechenergy.com/.well-known/agent-card.json
  - status: 404
    url: https://nanotechenergy.com/.well-known/security.txt
  - status: 0
    url: https://api.nanotechenergy.com/
  reason: not-a-software-company
  state: none
created: '2026-08-04'
description: 'Nanotech Energy is an advanced materials manufacturer that develops and produces graphene-based super materials and the energy-storage products built from them. Its catalog spans graphene powders, graphene oxide pastes, dispersions, conductive inks and conductive adhesives, silver nanowires, and non-flammable lithium-ion battery cells and packs aimed at home and grid energy storage, marine, household and electric-vehicle applications. The company also offers customer-facing testing, analysis and product development services to help customers scale a graphene formulation from concept to full production. It is a physical-goods manufacturer: it publishes a marketing and product website but no developer program, public API, SDK or machine-readable specification of any kind.'
layout: provider
modified: '2026-08-04'
name: Nanotech Energy
nav: Providers
network: true
overview: 'Nanotech Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Materials, Graphene, and Nanotechnology.


  Nanotech Energy''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanotech-energy/nanotech-energy-2026-08-07T184623.png
security:
- kind: domain-security
  name: Nanotech Energy Domain Security
  slug: nanotech-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nanotech-energy
tags:
- Company
- Manufacturing
- Materials
- Graphene
- Nanotechnology
- Batteries
- Energy Storage
- Energy
website: https://nanotechenergy.com/
---
