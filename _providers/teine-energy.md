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
- description: API for Teine Energy services (no public contract discovered)
  name: Teine Energy API
  slug: teine-energy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/teine-energy/hosts/teine-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teine-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/teine-energy/vendors/teine-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teine-energy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teine-energy.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.teine-energy.com/news/
- group: auth
  href: https://artifacts.apis.io/teine-energy/security/teine-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teine-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teine-energy.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.teine-energy.com despite probing common spec paths.
  evidence:
  - status: 0
    url: https://api.teine-energy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Teine Energy is one of Canada’s largest privately held energy companies. It operates across the energy value chain, including oil and gas production, renewable power generation, and energy services. The firm focuses on innovation and sustainability, investing in new technologies to improve efficiency and reduce environmental impact. With a strong presence in the Canadian market, Teine Energy serves industrial, commercial, and residential customers, delivering reliable energy solutions while pursuing growth opportunities both domestically and internationally.
image: https://images.prismic.io/teine/4fc9a354-4bb1-44e0-a514-fbec0856ba31_teine-energy_open-graph.jpg?auto=format%2Ccompress&rect=0%2C0%2C1200%2C630&w=1200&h=630&fit=max&q=72
layout: provider
modified: '2026-12-14'
name: Teine Energy
nav: Providers
network: true
overview: Teine Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Canada, Renewables, and Oil and Gas.
random_paper: 28
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teine Energy Domain Security
  slug: teine-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teine-energy
tags:
- Company
- Energy
- Canada
- Renewables
- Oil and Gas
website: https://teine-energy.com
---
