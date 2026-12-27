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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference for Kashikoi simulation platform
  name: Kashikoi API
  slug: kashikoi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kashikoi/llms/kashikoi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kashikoi-llms.txt
- group: other
  href: https://artifacts.apis.io/kashikoi/hosts/kashikoi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kashikoi-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.getkashikoi.com
- group: auth
  href: https://artifacts.apis.io/kashikoi/security/kashikoi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kashikoi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getkashikoi.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on documented hosts
  evidence:
  - status: 0
    url: https://api.getkashikoi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Kashikoi is an all‑in‑one simulation platform that lets you build, evaluate, and thoroughly test AI agents before they reach customers. It provides a sandbox environment for benchmarking, debugging, and refining AI workflows, helping developers ensure reliability and safety of their models.
image: https://framerusercontent.com/assets/XXLavJgoWWvPEqFGMdBuLjagmOc.png
layout: provider
modified: '2026-12-17'
name: Kashikoi
nav: Providers
network: true
overview: 'Kashikoi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Simulation, Benchmarking, Agent Testing, and Platform.


  Kashikoi''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kashikoi Domain Security
  slug: kashikoi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kashikoi
tags:
- Artificial Intelligence
- Simulation
- Benchmarking
- Agent Testing
- Platform
website: https://www.getkashikoi.com
---
