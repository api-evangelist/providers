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
- description: API information not publicly documented; the website provides product and technology details but no machine‑readable API spec.
  name: Reexen API
  slug: reexen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reexentechnology/llms/reexentechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reexentechnology-llms.txt
- group: other
  href: https://artifacts.apis.io/reexentechnology/hosts/reexentechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reexentechnology-hosts.yml
- group: auth
  href: https://artifacts.apis.io/reexentechnology/security/reexentechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reexentechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reexen.com
coverage:
  checked: '2026-12-24'
  detail: Homepage provides product info but no machine‑readable API spec was found.
  evidence:
  - status: 404
    url: https://www.reexen.com/openapi.json
  - status: 404
    url: https://www.reexen.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Reexen (九天睿芯) is a Chinese AI inference hardware company specializing in multi‑layer storage‑compute fusion chips. Their flagship products integrate high‑bandwidth flash and SRAM‑based compute‑in‑memory architectures, targeting large‑scale model inference, edge‑cloud collaboration, and low‑power data movement. The company emphasizes hybrid bonding vertical integration and offers AI inference boards, servers, and storage solutions for enterprise and cloud workloads.
layout: provider
modified: '2026-12-20'
name: Reexen
nav: Providers
network: true
overview: Reexen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Inference, High‑Bandwidth Flash, and Edge AI.
random_paper: 11
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reexen Domain Security
  slug: reexentechnology-domain-security
  summary_line: no transport/DNS hardening detected
slug: reexentechnology
tags:
- Inference
- High‑Bandwidth Flash
- Edge AI
website: https://reexen.com
---
