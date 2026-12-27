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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sortition-dk/security/sortition-dk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sortition-dk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sortition-dk/well-known/sortition-dk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sortition-dk-security.txt
- group: agent
  href: https://artifacts.apis.io/sortition-dk/well-known/sortition-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sortition-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/sortition-dk/hosts/sortition-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sortition-dk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sortition-dk/security/sortition-dk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sortition-dk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sortition-dk/security/sortition-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sortition-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sortition.dk/
coverage:
  checked: '2026-11-25'
  detail: The provider's website returns HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 404
    url: https://sortition.dk/openapi.json
  - status: 0
    url: https://api.sortition.dk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sortition Foundation is a Danish initiative promoting democratic decision‑making through random selection of citizens. It advocates citizen assemblies where randomly chosen, representative groups deliberate and decide on policy matters, aiming to improve transparency and reduce influence of career politicians and lobbyists. The foundation provides educational resources, organizes assemblies, and collaborates with the International Sortition Association (INSA) to advance this alternative form of democracy.
layout: provider
modified: '2026-11-25'
name: Sortition Foundation
nav: Providers
network: true
overview: Sortition Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Democracy, Citizen Assembly, Random Selection, Denmark, and Non-Profit.
random_paper: 15
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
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
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sortition Foundation Domain Security
  slug: sortition-dk-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Sortition Foundation Vulnerability Disclosure
  slug: sortition-dk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sortition-dk
tags:
- Democracy
- Citizen Assembly
- Random Selection
- Denmark
- Non-Profit
website: https://sortition.dk/
---
