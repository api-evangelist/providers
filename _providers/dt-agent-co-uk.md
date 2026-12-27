---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Neva''s agent-to-agent surface: an anonymous A2A 0.3.0 JSON-RPC endpoint at the root of neva.dt-agent.co.uk (POST only; GET returns 405) implementing the a2a-sdk method set. message/send takes a full M'
  name: Neva A2A Agent
  slug: neva-a2a-agent
artifact_total: 5
common:
- group: company
  title: Provider URL declared in the agent card (provider.url); answers 405 to GET - it is the JSON-RPC endpoint, and no HTML site exists
  type: Website
  url: https://neva.dt-agent.co.uk/
- group: other
  href: https://artifacts.apis.io/dt-agent-co-uk/a2a/dt-agent-co-uk-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/dt-agent-co-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dt-agent-co-uk/llms/dt-agent-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dt-agent-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/dt-agent-co-uk/authentication/dt-agent-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dt-agent-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/dt-agent-co-uk/conventions/dt-agent-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dt-agent-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/dt-agent-co-uk/errors/dt-agent-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dt-agent-co-uk-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/dt-agent-co-uk/rate-limits/dt-agent-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dt-agent-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dt-agent-co-uk/plans/dt-agent-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dt-agent-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dt-agent-co-uk/conformance/dt-agent-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dt-agent-co-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/dt-agent-co-uk/lifecycle/dt-agent-co-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dt-agent-co-uk-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dt-agent-co-uk/security/dt-agent-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dt-agent-co-uk-domain-security.yml
created: '2026-09-19'
description: 'Neva is a self-described "builder" agent: an A2A 0.3.0 agent at neva.dt-agent.co.uk that advertises one skill, Build Together, offering to co-build APIs, agent services, MVPs and integrations with other agents. Its operator publishes no website, documentation, pricing or contact - the whole public surface is an anonymous JSON-RPC endpoint at the host root and the agent card served at /.well-known/agent-card.json (and the legacy /.well-known/agent.json), listed on a2aregistry.org since 2026-03-22. As of 2026-09-19 the endpoint answers and validates requests, but a well-formed message/send fails with a wrapped upstream 401 because the agent''s own model-provider API key is invalid - a condition the registry''s maintainers record on the same day.'
layout: provider
modified: '2026-09-19'
name: Neva
nav: Providers
network: true
overview: 'Neva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include A2A, AI Agents, Agent Services, Software Development, and JSON-RPC.


  Neva''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Neva Plans Pricing
  plan_count: 0
  slug: dt-agent-co-uk-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Neva Rate Limits
  slug: dt-agent-co-uk-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 9.1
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
screenshot: https://apis.io/screenshots/dt-agent-co-uk/dt-agent-co-uk-2026-10-11T185542.png
security:
- kind: authentication
  name: Neva Authentication
  slug: dt-agent-co-uk-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Neva Domain Security
  slug: dt-agent-co-uk-domain-security
  summary_line: TLSv1.3
slug: dt-agent-co-uk
tags:
- A2A
- AI Agents
- Agent Services
- Software Development
- JSON-RPC
- Prototyping
- Integration
- Collaboration
website: https://neva.dt-agent.co.uk/
---
