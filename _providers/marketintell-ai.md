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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: MarketIntell Agentic Access
  operation_count: 76
  slug: marketintell-ai-agentic-access
  summary_line: 76 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Durable async, batch, polling, and cancellation contracts
  name: MarketIntell Agent Execution API
  slug: marketintell-ai-agent-execution-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Autonomous trading agent management
  name: MarketIntell Agents API
  slug: marketintell-ai-agents-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Alpha signal feed, backtesting, and performance
  name: MarketIntell Alpha API
  slug: marketintell-ai-alpha-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Stripe billing, subscriptions, and customer portal
  name: MarketIntell Billing API
  slug: marketintell-ai-billing-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Query the AI Brain with natural language
  name: MarketIntell Brain API
  slug: marketintell-ai-brain-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Broker connections (Alpaca OAuth, Hyperliquid, crypto-spot agent wallets)
  name: MarketIntell Brokers API
  slug: marketintell-ai-brokers-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Public, no-auth signal accuracy leaderboard (Sprint 3.1)
  name: MarketIntell Leaderboard API
  slug: marketintell-ai-leaderboard-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Public, no-auth verifiable track-record proof endpoints
  name: MarketIntell Proof API
  slug: marketintell-ai-proof-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Token screening by fundamentals or momentum
  name: MarketIntell Screener API
  slug: marketintell-ai-screener-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Chat session management
  name: MarketIntell Sessions API
  slug: marketintell-ai-sessions-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Trade signals (entry/stop/TP setups), stats, calibration, and benchmarks
  name: MarketIntell Signals API
  slug: marketintell-ai-signals-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Health, costs, and service info
  name: MarketIntell System API
  slug: marketintell-ai-system-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Trade intents, executed orders, trader ticks, and execution policy
  name: MarketIntell Trades API
  slug: marketintell-ai-trades-api
- baseURL: https://api.marketintell.ai
  baseurl_source: declared
  description: Webhook notification management
  name: MarketIntell Webhooks API
  slug: marketintell-ai-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Marketintell Ai Webhooks
  slug: marketintell-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/marketintell-ai/capabilities/marketintell-ai-capability-edges.yml
  title: MarketIntell Business Capability Map
  type: CapabilityMap
  url: capabilities/marketintell-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marketintell-ai/agentic-access/marketintell-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketintell-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/marketintell-ai/rate-limits/marketintell-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketintell-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketintell-ai/plans/marketintell-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketintell-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/rules/marketintell-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/marketintell-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/json-ld/marketintell-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketintell-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketintell-ai/vocabulary/marketintell-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketintell-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketintell-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/asyncapi/marketintell-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/marketintell-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/data-model/marketintell-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketintell-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/conventions/marketintell-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/marketintell-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/conventions/marketintell-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketintell-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marketintell-ai/authentication/marketintell-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketintell-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/errors/marketintell-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketintell-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketintell-ai/conformance/marketintell-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketintell-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marketintell-ai/llms/marketintell-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketintell-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/marketintell-ai/a2a/marketintell-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/marketintell-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/marketintell-ai/well-known/marketintell-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketintell-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketintell-ai/hosts/marketintell-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketintell-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketintell-ai/vendors/marketintell-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketintell-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://marketintell.ai/status
- group: start
  title: ''
  type: Login
  url: https://marketintell.ai/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://marketintell.ai/developers
- group: auth
  href: https://artifacts.apis.io/marketintell-ai/security/marketintell-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketintell-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketintell.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://marketintell.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.marketintell.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://marketintell.ai/for-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://marketintell.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketintell.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketintell.ai/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://marketintell.ai/.well-known/agent-skills/index.json
created: '2026-11-17'
description: MarketIntell provides AI-driven market intelligence, delivering sourced trade signals across crypto, US equities, options, and Indian equities. It offers a public on-chain track record, calibrated confidence scores, and a multi-asset copilot for agents. The platform showcases real USDC deployments and resolved markets, emphasizing transparency and auditability for traders and developers.
image: https://marketintell.ai/opengraph-image
json_schemas:
- name: AgentExecutionEnvelope
  property_count: 19
  slug: marketintell-ai-agent-execution-envelope
- name: Agent
  property_count: 11
  slug: marketintell-ai-agent
jsonld:
- class_count: 3
  name: Marketintell Ai Context
  property_count: 35
  slug: marketintell-ai-context
layout: provider
modified: '2026-11-17'
name: MarketIntell
nav: Providers
network: true
overview: 'MarketIntell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent Execution API, Agents API, Alpha API, and 11 more. Tagged areas include Artificial Intelligence, Market Intelligence, Cryptocurrency, Stocks, and Trading Signals.


  The MarketIntell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MarketIntell''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: MarketIntell Plans Pricing
  plan_count: 7
  slug: marketintell-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: MarketIntell Rate Limits
  slug: marketintell-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: MarketIntell API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 10
  slug: marketintell-ai-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/marketintell-ai/marketintell-ai-2026-12-08T230211.png
security:
- kind: authentication
  name: MarketIntell Authentication
  slug: marketintell-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarketIntell Domain Security
  slug: marketintell-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: marketintell-ai-approve-trade-intent
  slug: marketintell-ai-approve-trade-intent
  url: https://artifacts.apis.io/marketintell-ai/skills/marketintell-ai-approve-trade-intent.md
- name: marketintell-ai-billing-checkout-flow
  slug: marketintell-ai-billing-checkout-flow
  url: https://artifacts.apis.io/marketintell-ai/skills/marketintell-ai-billing-checkout-flow.md
- name: marketintell-ai-connect-and-withdraw-crypto-spot
  slug: marketintell-ai-connect-and-withdraw-crypto-spot
  url: https://artifacts.apis.io/marketintell-ai/skills/marketintell-ai-connect-and-withdraw-crypto-spot.md
- name: marketintell-ai-manage-webhooks
  slug: marketintell-ai-manage-webhooks
  url: https://artifacts.apis.io/marketintell-ai/skills/marketintell-ai-manage-webhooks.md
slug: marketintell-ai
tags:
- Artificial Intelligence
- Market Intelligence
- Cryptocurrency
- Stocks
- Trading Signals
website: https://marketintell.ai/
---
