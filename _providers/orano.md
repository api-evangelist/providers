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
  href: https://artifacts.apis.io/orano/hosts/orano-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orano-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.orano.group/fr/groupe/performance/management
- group: docs
  title: ''
  type: Documentation
  url: https://cdn.orano.group/orano/docs/default-source/orano-doc/groupe/publications-reference/tsn_2025_orano-melox.pdf?sfvrsn=ae67795c_10
- group: auth
  href: https://artifacts.apis.io/orano/security/orano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orano.group/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orano.group/fr/mentions-legales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orano.group/fr/mentions-legales
coverage:
  checked: '2026-11-24'
  detail: Orano publishes a corporate site and PDF reference publications on cdn.orano.group but no developer portal, API docs or contract on orano.group, www.orano.group, solutions.orano.group or api.orano.group (no DNS answer).
  evidence:
  - status: 200
    url: https://orano.group/
  - status: 200
    url: https://www.orano.group/developers
  - status: 200
    url: https://solutions.orano.group/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Orano is a French multinational nuclear fuel cycle company (uranium mining, conversion and enrichment, used-fuel recycling, nuclear logistics, dismantling and engineering), headquartered in Chatillon, France and majority-owned by the French State. Surfaced via the apidays Paris 2026 speaker list. No public developer program, API documentation or machine-readable contract was found on its hosts.
layout: provider
modified: '2026-11-24'
name: Orano
nav: Providers
network: true
overview: 'Orano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nuclear, Energy, Uranium, and France.


  Orano''s developer surface includes documentation and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orano Domain Security
  slug: orano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orano
tags:
- Company
- Nuclear
- Energy
- Uranium
- France
- Industrial
website: https://orano.group/
---
