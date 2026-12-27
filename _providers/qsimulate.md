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
  href: https://artifacts.apis.io/qsimulate/hosts/qsimulate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qsimulate-hosts.yml
- group: other
  href: https://artifacts.apis.io/qsimulate/vendors/qsimulate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qsimulate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qsimulate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qsimulate.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://qsimulate.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qsimulate
- group: auth
  href: https://artifacts.apis.io/qsimulate/security/qsimulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qsimulate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qsimulate.com/
coverage:
  checked: '2026-12-20'
  detail: The QSimulate website provides no machine‑readable API specification despite having a product site.
  evidence:
  - status: 404
    url: https://qsimulate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: QSimulate is the leading quantum simulation company, offering advanced quantum computing solutions for pharmaceutical research and other real‑world problems. Their world‑class team combines expertise in quantum technologies, life‑science applications, and software engineering to deliver innovative platforms that accelerate drug discovery and scientific insight.
layout: provider
modified: '2026-12-20'
name: QSimulate
nav: Providers
network: true
overview: QSimulate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Pharmaceutical Research, Simulation, and Life Sciences.
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QSimulate Domain Security
  slug: qsimulate-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qsimulate
tags:
- Company
- Quantum Computing
- Pharmaceutical Research
- Simulation
- Life Sciences
website: https://qsimulate.com/
---
