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
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: Unsigned calldata for the customer's own wallet to send.
  name: EventEdge Oracle Cancellation API
  slug: eventedge-oracle-cancellation-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  conformant_ops: 1
  description: A single payment to a single recipient.
  name: EventEdge Oracle One-time payments API
  slug: eventedge-oracle-one-time-payments-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: Signed once by the customer, charged by your renewal job.
  name: EventEdge Oracle Recurring payments API
  slug: eventedge-oracle-recurring-payments-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: A transfer from the merchant's own wallet back to the wallet that paid.
  name: EventEdge Oracle Refunds API
  slug: eventedge-oracle-refunds-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  conformant_ops: 1
  description: Liveness.
  name: EventEdge Oracle Service API
  slug: eventedge-oracle-service-api
- baseURL: https://api.p2flux.com
  baseurl_source: declared
  description: The Subscriptions API from EventEdge Oracle — 1 operation(s) for subscriptions.
  name: EventEdge Oracle Subscriptions API
  slug: eventedge-oracle-subscriptions-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/eventedge-oracle/plans/eventedge-oracle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eventedge-oracle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eventedge-oracle/rate-limits/eventedge-oracle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventedge-oracle-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/eventedge-oracle/capabilities/eventedge-oracle-capability-edges.yml
  title: EventEdge Oracle Business Capability Map
  type: CapabilityMap
  url: capabilities/eventedge-oracle-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://edge.arakelproof.space/mcp
- group: agent
  href: https://artifacts.apis.io/eventedge-oracle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/eventedge-oracle/overlays/eventedge-oracle-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eventedge-oracle-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://edge.arakelproof.space
created: '2026-09-15'
description: Read-only, machine-readable prediction-market context (Polymarket + Kalshi) built for autonomous AI agents. Provides decision-support data only (no trade execution), accessed via the x402 pay-per-request payment protocol (USDC on Base). Exposes a REST API (OpenAPI 3.1), a live remote MCP server, an A2A agent card backed by a live /a2a JSON-RPC endpoint, and llms.txt / ai-plugin / x402 discovery surfaces.
layout: provider
mcp_servers:
- description: ''
  name: EventEdge Oracle MCP Server
  slug: mcp
modified: '2026-09-15'
name: EventEdge Oracle
nav: Providers
network: true
overview: 'EventEdge Oracle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cancellation API, One-time payments API, Recurring payments API, and 3 more. Tagged areas include Prediction Markets, x402, AI Agents, Polymarket, and Kalshi.


  The EventEdge Oracle catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: EventEdge Oracle Plans Pricing
  plan_count: 0
  slug: eventedge-oracle-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: EventEdge Oracle Rate Limits
  slug: eventedge-oracle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: EventEdge Oracle API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: eventedge-oracle-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 54.2
    developer_ergonomics: 25.0
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 30.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EventEdge Oracle Authentication
  slug: eventedge-oracle-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EventEdge Oracle Domain Security
  slug: eventedge-oracle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: eventedge-cross-market-check
  slug: eventedge-oracle-cross-market-check
  url: https://artifacts.apis.io/eventedge-oracle/skills/eventedge-oracle-cross-market-check.md
- name: eventedge-decision-context
  slug: eventedge-oracle-decision-context
  url: https://artifacts.apis.io/eventedge-oracle/skills/eventedge-oracle-decision-context.md
slug: eventedge-oracle
tags:
- Prediction Markets
- x402
- AI Agents
- Polymarket
- Kalshi
- Market Context
- Decision Support
- Finance
- A2A
website: https://edge.arakelproof.space
---
