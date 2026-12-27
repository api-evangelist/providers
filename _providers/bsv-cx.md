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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bsv-cx/llms/bsv-cx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bsv-cx-llms.txt
- group: agent
  href: https://artifacts.apis.io/bsv-cx/well-known/bsv-cx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bsv-cx-well-known.yml
- group: other
  href: https://artifacts.apis.io/bsv-cx/hosts/bsv-cx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bsv-cx-hosts.yml
- group: other
  href: https://artifacts.apis.io/bsv-cx/vendors/bsv-cx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bsv-cx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bsv-cx/security/bsv-cx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bsv-cx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bsv.cx/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://bsv.cx/mcp
  - status: 200
    url: https://bsv.cx/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: bsv.cx provides a trustless timestamping service for Bitcoin SV blockchain data. Users can submit evidence to be recorded on-chain, creating immutable proof of existence and timing without relying on any third‑party. The platform emphasizes privacy, decentralization, and free verification, enabling developers and auditors to embed verifiable timestamps into applications and workflows.
image: https://bsv.cx/og/home.png
layout: provider
modified: '2026-11-03'
name: bsv.cx
nav: Providers
network: true
overview: bsv.cx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Timestamping, Blockchain, Verification, and Trustless.
random_paper: 35
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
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
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: bsv.cx Domain Security
  slug: bsv-cx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bsv-cx
tags:
- Bitcoin
- Timestamping
- Blockchain
- Verification
- Trustless
website: https://bsv.cx/
---
