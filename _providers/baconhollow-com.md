---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Anonymous A2A 0.3.0 agent at https://baconhollow.com (JSON-RPC, POST only). Four skills: portfolio-status, weather-forecast-edge, market-scan and oracle-picks. message/send and tasks/get are implement'
  name: Bot Hub (A2A)
  slug: bot-hub-a2a
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/baconhollow-com/security/baconhollow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baconhollow-com-domain-security.yml
- group: company
  title: Registrable domain; serves no HTML — GET / answers 405 (POST-only A2A JSON-RPC endpoint)
  type: Website
  url: https://baconhollow.com/
- group: other
  href: https://artifacts.apis.io/baconhollow-com/a2a/baconhollow-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/baconhollow-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/baconhollow-com/well-known/baconhollow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baconhollow-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/baconhollow-com/authentication/baconhollow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baconhollow-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/baconhollow-com/conformance/baconhollow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baconhollow-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/baconhollow-com/lifecycle/baconhollow-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/baconhollow-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/baconhollow-com/llms/baconhollow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baconhollow-com-llms.txt
- group: commercial
  href: https://artifacts.apis.io/baconhollow-com/plans/baconhollow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baconhollow-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/baconhollow-com/rate-limits/baconhollow-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/baconhollow-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/baconhollow-com/packages/baconhollow-com-packages.yml
  title: ''
  type: Packages
  url: packages/baconhollow-com-packages.yml
- group: other
  href: https://artifacts.apis.io/baconhollow-com/regulatory/baconhollow-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/baconhollow-com-regulatory-posture.yml
created: '2026-09-19'
description: 'Bot Hub is an anonymous, read-only A2A agent for Kalshi prediction markets served from baconhollow.com and listed on a2aregistry.org. Its agent card (protocolVersion 0.3.0, JSON-RPC transport, no authentication) declares four skills — portfolio status for a set of trading bots, weather-forecast edge on Kalshi temperature markets computed from GFS forecasts with a calibrated normal CDF model, a market scan, and "Weather Oracle" trading picks with tier-based access and a buyer sign-up — and a live anonymous message/send returned a six-strategy catalog, every strategy marked "testing" with no live track record and one "deprecated". The agent is the entire published surface: the apex answers 405 to GET, there is no www host, no web page, documentation, OpenAPI, MCP server, llms.txt, pricing, terms, privacy policy or operator identity anywhere, and the registry lists the author as Unknown. The domain was registered 2026-02-20.'
layout: provider
modified: '2026-09-19'
name: Bot Hub
nav: Providers
network: true
overview: 'Bot Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, A2A, Autonomous Agents, Prediction Markets, and Kalshi.


  Bot Hub''s developer surface includes authentication and 11 more developer resources.'
plans:
- name: Bot Hub Plans Pricing
  plan_count: 0
  slug: baconhollow-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Bot Hub Rate Limits
  slug: baconhollow-com-rate-limits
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
    artifact_dirs: 14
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
screenshot: https://apis.io/screenshots/baconhollow-com/baconhollow-com-2026-10-11T182020.png
security:
- kind: authentication
  name: Bot Hub Authentication
  slug: baconhollow-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Bot Hub Domain Security
  slug: baconhollow-com-domain-security
  summary_line: TLSv1.3
slug: baconhollow-com
tags:
- AI Agents
- A2A
- Autonomous Agents
- Prediction Markets
- Kalshi
- Trading Signals
- Weather
- Agent-Native
website: https://baconhollow.com/
---
