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
- description: API surface referenced by console and mall subdomains, but no machine‑readable contract found.
  name: OriginQC API
  slug: originqc-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/origin-quantum-computing-technology-hefei-co-ltd/hosts/origin-quantum-computing-technology-hefei-co-ltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/origin-quantum-computing-technology-hefei-co-ltd-hosts.yml
- group: auth
  href: https://artifacts.apis.io/origin-quantum-computing-technology-hefei-co-ltd/security/origin-quantum-computing-technology-hefei-co-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origin-quantum-computing-technology-hefei-co-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://originqc.com.cn
coverage:
  checked: '2026-12-14'
  detail: OpenAPI endpoint returned HTML shell instead of a spec, and the site serves only JavaScript‑rendered pages.
  evidence:
  - status: 200
    url: https://console.originqc.com.cn/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Origin Quantum Computing Technology Hefei Co Ltd (OriginQC) develops and commercializes autonomous, controllable quantum computing hardware and cloud services in China. The company focuses on superconducting quantum processors, integrated quantum control systems, quantum operating systems, software stacks, and cloud platforms that enable users to run real quantum workloads. It also promotes quantum education and industry applications, aiming to advance China’s self‑reliant quantum computing ecosystem.
layout: provider
modified: '2026-12-14'
name: Origin Quantum Computing Technology Hefei Co Ltd
nav: Providers
network: true
overview: Origin Quantum Computing Technology Hefei Co Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Hardware, Cloud Services, and Education.
random_paper: 10
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 18.4
      score: 2.8
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Origin Quantum Computing Technology Hefei Co Ltd Domain Security
  slug: origin-quantum-computing-technology-hefei-co-ltd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: origin-quantum-computing-technology-hefei-co-ltd
tags:
- Company
- Quantum Computing
- Hardware
- Cloud Services
- Education
website: https://originqc.com.cn
---
