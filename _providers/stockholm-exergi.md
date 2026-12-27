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
- group: other
  href: https://artifacts.apis.io/stockholm-exergi/hosts/stockholm-exergi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockholm-exergi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stockholm-exergi/security/stockholm-exergi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockholm-exergi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockholmexergi.se/
coverage:
  checked: '2026-10-15'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.stockholmexergi.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Stockholm Exergi is a Swedish energy company providing district heating, cooling and electricity to the Stockholm region. It operates a modern, sustainable energy system, focusing on circular heat solutions, renewable energy integration, and carbon reduction. The company serves residential, commercial and industrial customers, offering transparent pricing, digital services, and a commitment to environmental responsibility. Through its extensive network, Stockholm Exergi aims to deliver reliable, efficient energy while supporting Sweden’s climate goals.
image: https://www.stockholmexergi.se/wp-content/themes/fortum-varme/assets/images/share-og-fallback.png
layout: provider
modified: '2026-10-15'
name: Stockholm Exergi
nav: Providers
network: true
overview: Stockholm Exergi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, District Heating, Sustainability, and Sweden.
random_paper: 29
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stockholm-exergi/stockholm-exergi-2026-11-03T143833.png
security:
- kind: domain-security
  name: Stockholm Exergi Domain Security
  slug: stockholm-exergi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockholm-exergi
tags:
- Company
- Energy
- District Heating
- Sustainability
- Sweden
website: https://stockholmexergi.se/
---
