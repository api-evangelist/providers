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
- group: auth
  href: https://artifacts.apis.io/salus/security/salus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usesalus.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usesalus.ai/pricing
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.usesalus.ai/trust
created: '2026-07-17'
description: Salus provides runtime validation and governance for AI agents. It sits between an agent and its tools as a policy-aware proxy that intercepts each action before it executes, then clarifies, rewrites, escalates for human review, or blocks it against organizational policies — managing commit-time risk on financial transfers, appointment changes, and data modifications before they alter customer data, finances, or records. Integration requires only an endpoint URL change (no agent rewrite), and Salus works across OpenAI, Anthropic, Gemini, LangChain, LangGraph, CrewAI, Retell, Vapi, and custom tools. Capabilities include evidence-based validation, PII detection, budget and loop protection, idempotency checks, human-in-the-loop escalation, self-repair of blocked actions, and integrated evals and observability. Salus is a Y Combinator (Winter 2026) company based in San Francisco.
image: https://www.usesalus.ai/og.svg
layout: provider
modified: '2026-07-21'
name: Salus
nav: Providers
network: true
overview: 'Salus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Runtime Validation, Agent Governance, and AI Safety.


  Salus'' developer surface includes pricing and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salus/salus-2026-09-02T154332.png
security:
- kind: domain-security
  name: Salus Domain Security
  slug: salus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salus
tags:
- Company
- AI Agents
- Runtime Validation
- Agent Governance
- AI Safety
- Guardrails
- Developer Tools
- Infrastructure
website: https://www.usesalus.ai/
---
