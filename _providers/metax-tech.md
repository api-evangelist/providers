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
  href: https://artifacts.apis.io/metax-tech/hosts/metax-tech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metax-tech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/metax-tech/security/metax-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metax-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metax-tech.com
- group: company
  title: ''
  type: Website
  url: https://www.metax-tech.com/
coverage:
  checked: '2026-12-19'
  detail: Unable to retrieve OpenAPI spec from known API hosts; no machine‑readable documentation found.
  evidence:
  - status: error
    url: https://api.metax-tech.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MetaX (沐曦MetaX) is a Chinese technology company specializing in GPU‑accelerated computing platforms for enterprises. It offers a portfolio of GPU‑based cloud services, AI inference solutions, and high‑performance computing hardware designed to enable large‑scale data processing, scientific research, and intelligent applications. The company’s mission is to democratize access to powerful GPU resources, providing scalable, secure, and cost‑effective infrastructure for businesses and developers worldwide.
layout: provider
modified: '2026-12-15'
name: 沐曦MetaX
nav: Providers
network: true
overview: 沐曦MetaX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GPU, Cloud Computing, Artificial Intelligence, and High Performance Computing.
random_paper: 8
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 沐曦MetaX Domain Security
  slug: metax-tech-domain-security
  summary_line: no transport/DNS hardening detected
slug: metax-tech
tags:
- Company
- GPU
- Cloud Computing
- Artificial Intelligence
- High Performance Computing
website: https://www.metax-tech.com
---
