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
  href: https://artifacts.apis.io/terra-quantum/hosts/terra-quantum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/terra-quantum-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://terraquantum.swiss/publications/security/
- group: company
  title: ''
  type: Newsroom
  url: https://terraquantum.swiss/news/
- group: auth
  href: https://artifacts.apis.io/terra-quantum/security/terra-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terra-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terraquantum.swiss
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine‑readable contract was found on the provider's domain or subdomains.
  evidence:
  - status: 0
    url: https://api.terraquantum.swiss/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Terra Quantum provides Quantum as a Service, offering quantum algorithms, quantum computing platforms, and quantum‑secure solutions. Their portfolio includes quantum‑enhanced AI, post‑quantum cryptography assessments, quantum key distribution, and industry‑specific optimization tools for energy, finance, and life sciences. The company positions itself as a leader in the second quantum revolution, delivering hybrid quantum‑classical models and secure communications for enterprises.
image: https://terraquantum.swiss/assets/mcbmjl56-home-image.jpg
layout: provider
modified: '2026-12-17'
name: Terra Quantum
nav: Providers
network: true
overview: Terra Quantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Quantum AI, Post-Quantum Security, and Industry Solutions.
random_paper: 6
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 6.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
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
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Terra Quantum Domain Security
  slug: terra-quantum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: terra-quantum
tags:
- Company
- Quantum Computing
- Quantum AI
- Post-Quantum Security
- Industry Solutions
website: https://terraquantum.swiss
---
