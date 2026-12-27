---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: conformant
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/cuilabs-io/a2a/cuilabs-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cuilabs-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/cuilabs-io/well-known/cuilabs-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cuilabs-io-security.txt
- group: agent
  href: https://artifacts.apis.io/cuilabs-io/well-known/cuilabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuilabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuilabs-io/hosts/cuilabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cuilabs-io-hosts.yml
- group: other
  title: 'HEOSSI (Pte.) Ltd. — Bee: Quantum Intelligence'
  type: Successor
  url: https://bee.heossi.com/
coverage:
  checked: '2026-12-24'
  detail: cuilabs.io and bee.cuilabs.io no longer resolve (domain in redemptionPeriod/pendingDelete) and the Bee SDK, MCP package and GitHub org (cuilabs -> heossihq) are now published by HEOSSI (Pte.) Ltd. from bee.heossi.com.
  evidence:
  - status: NXDOMAIN
    url: https://cuilabs.io/
  - status: 301
    url: https://github.com/cuilabs/bee-community
  - status: 404
    url: https://api.github.com/orgs/cuilabs
  reason: defunct
  state: none
created: '2026-12-24'
description: CUI Labs (Pte.) Ltd. published Bee — The Progressive Intelligence Engine, a tiered, domain-specialized LLM (code, security and quantum) offered as a hosted chat-completions API with an official Python SDK (bee-sdk on PyPI) and a stdio MCP server listed in the official MCP Registry as io.github.cuilabs/bee. The cuilabs.io domain has since lapsed (NXDOMAIN, registry status redemptionPeriod/pendingDelete), the cuilabs GitHub organization now redirects to heossihq, and the same bee-sdk package is published by HEOSSI (Pte.) Ltd. from bee.heossi.com, so the Bee developer surface now lives under the HEOSSI brand rather than this record.
layout: provider
modified: '2026-12-24'
name: CUI Labs
nav: Providers
network: true
overview: CUI Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, MCP, and Quantum Computing.
random_paper: 0
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: cuilabs-io
tags:
- Company
- Artificial Intelligence
- LLM
- MCP
- Quantum Computing
- Defunct
---
