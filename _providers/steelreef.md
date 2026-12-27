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
- description: Steelreef provides an API for accessing emissions-to-energy data and services. Documentation is available on the company website.
  name: Steelreef API
  slug: steelreef-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/steelreef/hosts/steelreef-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steelreef-hosts.yml
- group: other
  href: https://artifacts.apis.io/steelreef/vendors/steelreef-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steelreef-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://steelreef.ca/news/
- group: other
  title: ''
  type: Leadership
  url: https://steelreef.ca/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/steelreef/security/steelreef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steelreef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steelreef.ca
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steelreef.ca/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steelreef.ca/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://steelreef.ca/contact/
coverage:
  checked: '2026-12-14'
  detail: Steelreef website provides no public API documentation or machine‑readable contract; only a corporate site with marketing content.
  evidence:
  - status: 0
    url: https://api.steelreef.ca/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Steelreef is a Canadian company pioneering emissions-to-energy practices. It captures flare gas that would otherwise be released into the atmosphere and converts it into usable energy for heating homes, drying crops, and fueling operations. With roots in Saskatchewan, Steelreef aims to reduce emissions and support the energy transition by providing a lower‑carbon energy source, expanding its infrastructure to meet growing electricity demand while promoting sustainability and community impact.
image: https://steelreef.ca/wp-content/uploads/2024/10/OG-image.jpg
layout: provider
modified: '2026-12-14'
name: Steelreef
nav: Providers
network: true
overview: 'Steelreef is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include flare gas capture, Emissions to Energy, Energy Transition, Electricity Generation, and Infrastructure.


  Steelreef''s developer surface includes support and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Steelreef Domain Security
  slug: steelreef-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steelreef
tags:
- flare gas capture
- Emissions to Energy
- Energy Transition
- Electricity Generation
- Infrastructure
website: https://steelreef.ca
---
