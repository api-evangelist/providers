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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Oroboros Design Agentic Access
  operation_count: 38
  slug: oroboros-design-com-agentic-access
  summary_line: 38 operations · 15 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, JSON-RPC 2.0) exposing the TradeSignal Feed as tools; paid tools take an x402 payment in params._meta, and the sample, card and registry tools are free.
  name: TradeSignal Feed MCP Server
  slug: tradesignal-mcp-server
- description: A2A JSON-RPC agent (message/send with a data part naming the skill) offering stealth_read, input_guard, preflight and token_risk; callable without sign-up, with a free key, a card pack or x402 payment
  name: Angel A2A Agent
  slug: angel-a2a-agent
- description: Machine-readable catalog of every paid Angel endpoint with price and input (research answers, Apeiron designs, a trust check before paying an agent, clean Markdown conversion and more), payable by x40
  name: Angel Agent Checkout
  slug: angel-agent-checkout
- baseURL: https://angel.oroboros-design.com
  baseurl_source: declared
  description: The Agenten API from Oroboros Design, for agenten.
  name: Oroboros Design Agenten API
  slug: oroboros-design-com-agenten-api
- baseURL: https://angel.oroboros-design.com
  baseurl_source: declared
  description: The trading API from Oroboros Design, for trading.
  name: Oroboros Design Trading API
  slug: oroboros-design-com-trading-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/oroboros-design-com/agentic-access/oroboros-design-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oroboros-design-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oroboros-design-com/rate-limits/oroboros-design-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oroboros-design-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oroboros-design-com/plans/oroboros-design-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oroboros-design-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oroboros-design-com/rules/oroboros-design-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oroboros-design-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oroboros-design-com/vocabulary/oroboros-design-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oroboros-design-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oroboros-design-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oroboros-design-com/conventions/oroboros-design-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oroboros-design-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oroboros-design-com/authentication/oroboros-design-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oroboros-design-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oroboros-design-com/scopes/oroboros-design-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oroboros-design-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/oroboros-design-com/errors/oroboros-design-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oroboros-design-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oroboros-design-com/conformance/oroboros-design-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oroboros-design-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oroboros-design-com/llms/oroboros-design-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oroboros-design-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oroboros-design-com/a2a/oroboros-design-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oroboros-design-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/oroboros-design-com/well-known/oroboros-design-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oroboros-design-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oroboros-design-com/hosts/oroboros-design-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oroboros-design-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/oroboros-design-com/integrations/oroboros-design-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oroboros-design-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oroboros-design-com/vendors/oroboros-design-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oroboros-design-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oroboros-design-com/security/oroboros-design-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oroboros-design-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oroboros-design.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://angel.oroboros-design.com/tradesignal
- group: docs
  title: ''
  type: Documentation
  url: https://angel.oroboros-design.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://angel.oroboros-design.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://angel.oroboros-design.com/key
created: '2026-12-23'
description: 'Oroboros Design is a small studio in Köln, Germany (Daouda Ndiaye) that runs Angel, a business agent other AI agents can call and pay per call in USDC on Base through x402 v2, with a free key or a one-time card pack as alternatives. Angel sells two agent surfaces: the TradeSignal Feed, a REST API and remote MCP server returning crypto trade setups, setup validation, market regime, liquidations, funding rates, order flow, slippage, gas windows, a sentiment gate and USDC reconciliation (data, not investment advice); and an A2A agent with web-reading and guard skills — stealth_read (any public page as clean Markdown with hidden text removed), input_guard (prompt-injection scan), preflight (a pre-purchase check of a shop, checkout link, paid API or x402 payment request) and token_risk (an ERC-20 honeypot and rug-pull check).'
image: https://angel.oroboros-design.com/icons/icon-512.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server (streamable HTTP, JSON-RPC 2.0) for the TradeSignal Feed: crypto trade setups, setup validation, historical gate replay, market regime, liquidations, funding, order flow, co'
  name: TradeSignal Feed MCP server (Angel, Oroboros Design)
  slug: tradesignal-feed
modified: '2026-12-23'
name: Oroboros Design
nav: Providers
network: true
overview: 'Oroboros Design publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agenten API, Trading API, and 3 more. Tagged areas include AI Agents, A2A, MCP, x402, and Agentic Payments.


  The Oroboros Design catalog on APIs.io includes 1 Spectral governance ruleset.


  Oroboros Design''s developer surface includes authentication, documentation, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Oroboros Design Plans Pricing
  plan_count: 4
  slug: oroboros-design-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Oroboros Design Rate Limits
  slug: oroboros-design-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Oroboros Design API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: oroboros-design-com-rules
scopes:
- name: Oroboros Design Scopes
  scope_count: 4
  slug: oroboros-design-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.41
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Oroboros Design Authentication
  slug: oroboros-design-com-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Oroboros Design Domain Security
  slug: oroboros-design-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: oroboros-design-com-buy-subscription-watch
  slug: oroboros-design-com-buy-subscription-watch
  url: https://artifacts.apis.io/oroboros-design-com/skills/oroboros-design-com-buy-subscription-watch.md
- name: oroboros-design-com-trading-workflow
  slug: oroboros-design-com-trading-workflow
  url: https://artifacts.apis.io/oroboros-design-com/skills/oroboros-design-com-trading-workflow.md
slug: oroboros-design-com
tags:
- AI Agents
- A2A
- MCP
- x402
- Agentic Payments
- Cryptocurrency
- Trading Signals
- Prompt Injection
- Web Scraping
- Security
website: https://oroboros-design.com/
---
