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
- group: agent
  href: https://artifacts.apis.io/mogura/llms/mogura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mogura-llms.txt
- group: other
  href: https://artifacts.apis.io/mogura/hosts/mogura-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mogura-hosts.yml
- group: other
  href: https://artifacts.apis.io/mogura/vendors/mogura-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mogura-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mogura/security/mogura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mogura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mogura.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mogura.ai/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Mogura is a research lab that studies autonomous organizations in the agent economy. It builds AI agents like Bizzy that run small businesses and offers an Answer Engine Optimization (AEO) tool to measure how chat‑bots and personal agents perceive brands, providing recommendations to improve AI‑driven recommendations. The lab explores how AI agents can operate businesses, handle transactions, and shape market dynamics.
layout: provider
modified: '2026-12-22'
name: Mogura
nav: Providers
network: true
overview: Mogura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Research, Autonomous Organizations, AI Agents, and Answer Engine Optimization.
random_paper: 11
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mogura Domain Security
  slug: mogura-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mogura
tags:
- Research
- Autonomous Organizations
- AI Agents
- Answer Engine Optimization
website: https://mogura.ai/
---
