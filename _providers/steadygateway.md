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
- description: OpenAI-compatible HTTP API for enterprise LLM inference across GLM, Qwen, MiniMax, DeepSeek and Kimi. Contract-gated — the base URL and credentials are issued per contract, and no OpenAPI definition i
  name: SteadyGateway Gateway
  slug: steadygateway-gateway
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/steadygateway/security/steadygateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadygateway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steadygateway.com
- group: docs
  title: ''
  type: Documentation
  url: https://steadygateway.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://steadygateway.com/pricing
- group: agent
  title: ''
  type: LLMsTxt
  url: https://steadygateway.com/llms.txt
created: '2026-08-13'
description: 'Enterprise AI gateway providing production access to leading model families — GLM, Qwen, MiniMax, DeepSeek and Kimi — through a single OpenAI-compatible interface under one contract, with governed controls, per-customer isolation, documented model-freshness evidence, and a 99.9% availability commitment carrying tiered service credits. Access is CONTRACT-GATED: there is no self-serve signup, no published base URL and no public OpenAPI definition. The base URL and credentials are issued per contract, so the publicly consumable surface is an llms.txt plus buyer-oriented guides, a model catalogue and freshness benchmarks.'
layout: provider
modified: '2026-08-17'
name: SteadyGateway
nav: Providers
network: true
overview: 'SteadyGateway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise AI gateway, Inference, Model Routing, OpenAI-compatible API, and AI Infrastructure.


  SteadyGateway''s developer surface includes documentation, pricing, and 3 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.15
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/steadygateway/steadygateway-2026-09-02T160826.png
security:
- kind: domain-security
  name: SteadyGateway Domain Security
  slug: steadygateway-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steadygateway
tags:
- Enterprise AI gateway
- Inference
- Model Routing
- OpenAI-compatible API
- AI Infrastructure
- Model access aggregation
- Qwen
- DeepSeek
- GLM
- Kimi
- Mini Max
- Contract Only
- Agent-Native
website: https://steadygateway.com
---
