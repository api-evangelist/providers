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
api_count: 1
apis:
- description: API for searching pages and retrieving price data from Pristavla
  name: Pristavla API
  slug: pristavla-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pristavla-no/llms/pristavla-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pristavla-no-llms.txt
- group: agent
  href: https://artifacts.apis.io/pristavla-no/well-known/pristavla-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pristavla-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/pristavla-no/hosts/pristavla-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pristavla-no-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pristavla.no/status/
- group: auth
  href: https://artifacts.apis.io/pristavla-no/security/pristavla-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pristavla-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pristavla.no/
- group: docs
  title: ''
  type: Documentation
  url: https://pristavla.no/bruk-tallene/
- group: docs
  title: ''
  type: APIReference
  url: https://pristavla.no/bruk-tallene/#api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pristavla.no/om/#personvern
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pristavla.no/om/
created: '2026-11-21'
description: Datamynt AS operates Pristavla, a Norwegian service providing daily price information for fuel, electricity, taxes, and other commodities sourced from open data. The platform aggregates diesel, gasoline, electricity rates, interest rates, food prices, currency exchange, and various fees, presenting them in a clear breakdown so users can see what they are paying for. It updates multiple times daily and offers searchable historical data across Norway.
image: https://pristavla.no/og/index.png?v=1b982d009dd8f45f
layout: provider
modified: '2026-11-21'
name: Datamynt AS
nav: Providers
network: true
overview: 'Datamynt AS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Norway, Prices, and Energy.


  Datamynt AS''s developer surface includes documentation, API reference, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 16.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Datamynt AS Domain Security
  slug: pristavla-no-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pristavla-no
tags:
- Finance
- Data
- Norway
- Prices
- Energy
website: https://pristavla.no/
---
