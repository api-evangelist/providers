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
  href: https://artifacts.apis.io/prosetta-biosciences/hosts/prosetta-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prosetta-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/prosetta-biosciences/vendors/prosetta-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prosetta-biosciences-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://prosetta.com/news
- group: auth
  href: https://artifacts.apis.io/prosetta-biosciences/security/prosetta-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosetta-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prosetta.com
coverage:
  checked: '2026-12-17'
  detail: The company website provides only corporate information and no developer or API documentation.
  evidence:
  - status: 200
    url: https://prosetta.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Prosetta Biosciences is a San Francisco based biotechnology company that creates innovative therapeutics for diseases. Their work focuses on identifying and advancing novel small molecules that modulate assembly of multi-protein complexes within cells, aiming to develop treatments for a range of conditions. The company leverages cutting‑edge chemistry and biology to discover and optimize drug candidates, collaborating with academic and industry partners to translate discoveries into clinical candidates.
image: http://static1.squarespace.com/static/655f95bb44ab605bebddeda8/t/67e8767f7198a645f85c925f/1743287935135/PBS-Logo-495x180-Transparent-colour.png?format=1500w
layout: provider
modified: '2026-12-17'
name: Prosetta Biosciences
nav: Providers
network: true
overview: Prosetta Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Therapeutics, Small Molecule, Protein Complexes, and San Francisco.
random_paper: 6
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prosetta Biosciences Domain Security
  slug: prosetta-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prosetta-biosciences
tags:
- Biotechnology
- Therapeutics
- Small Molecule
- Protein Complexes
- San Francisco
website: https://prosetta.com
---
