---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'One operation: POST /v1/select with JSON {query, top_n?, constraints?, weights?, caller_agent?} returns ordered MCP/A2A candidates with an absolute 0-1 hybrid-fit score (0.55 usable, 0.72+ strong). Fr'
  name: Priorflow Intelligent Agent/Service Selector API
  slug: priorflow-select-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://agentopt.app/
- group: docs
  title: ''
  type: Documentation
  url: https://agentopt.app/info
- group: start
  title: ''
  type: GettingStarted
  url: https://agentopt.app/info#integrate
- group: other
  title: ''
  type: Playground
  url: https://agentopt.app/try
- group: commercial
  title: ''
  type: Pricing
  url: https://agentopt.app/upgrade
- group: start
  title: ''
  type: SignUp
  url: https://agentopt.app/upgrade
- group: operate
  title: ''
  type: StatusPage
  url: https://agentopt.app/status
- group: other
  href: https://artifacts.apis.io/agentopt-app/a2a/agentopt-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentopt-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentopt-app/well-known/agentopt-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentopt-app-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agentopt-app/llms/agentopt-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentopt-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentopt-app/authentication/agentopt-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentopt-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentopt-app/conventions/agentopt-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentopt-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentopt-app/errors/agentopt-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentopt-app-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/agentopt-app/rate-limits/agentopt-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentopt-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentopt-app/plans/agentopt-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentopt-app-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/agentopt-app/sandbox/agentopt-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentopt-app-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agentopt-app/conformance/agentopt-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentopt-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentopt-app/lifecycle/agentopt-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentopt-app-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agentopt-app/security/agentopt-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentopt-app-domain-security.yml
created: '2026-09-19'
description: Priorflow Intelligent Agent/Service Selector is a hosted, agent-native selection service at agentopt.app, operated by Vitaly Kantorovich, that ranks curated MCP servers and A2A agents for a natural-language task under stated constraints (reliability, cost, latency, autonomy, maturity) using hybrid structured + semantic matching over a catalog of about 5,000 active / 7,900 total candidates — "registries help agents find candidates; Priorflow helps agents choose among them". The whole product is one JSON operation, POST https://agentopt.app/v1/select, with an open free tier (no key, four fields, top_n <= 5, roughly 20/min · 120/hour · 500/day per IP) and a paid X-API-Key tier sold as Stripe Checkout "select packs" that unlocks rich fields and top_n <= 20. It is described by an A2A agent card at /.well-known/agent-card.json (protocolVersion "1.0", two skills, conformant) whose vendor block is also the only machine-readable contract; the operator states plainly that the host is
  not an MCP server and runs no A2A task runtime, and publishes no OpenAPI, SDK, terms of service or privacy policy.
layout: provider
modified: '2026-09-19'
name: Priorflow
nav: Providers
network: true
overview: 'Priorflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agent Discovery, Agent Selection, A2A, and MCP.


  Priorflow''s developer surface includes documentation, getting-started guide, pricing, signup flow, authentication, sandbox, and 13 more developer resources.'
plans:
- name: Priorflow Plans Pricing
  plan_count: 2
  slug: agentopt-app-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Priorflow Rate Limits
  slug: agentopt-app-rate-limits
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 47.6
  previous_composite: 29.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentopt-app/agentopt-app-2026-10-11T093052.png
security:
- kind: authentication
  name: Priorflow Authentication
  slug: agentopt-app-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: Priorflow Domain Security
  slug: agentopt-app-domain-security
  summary_line: TLSv1.2
slug: agentopt-app
tags:
- AI Agents
- Agent Discovery
- Agent Selection
- A2A
- MCP
- Agent Orchestration
- Tool Ranking
- Semantic Search
- Agent-Native
website: https://agentopt.app/
---
