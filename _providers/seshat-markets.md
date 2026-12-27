---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from Seshat Markets — 7 operation(s) for agent.
  name: Seshat Markets Agent API
  phrasing_intents:
  - id: getKronosAgentTrackRecord
    intent: Get the agent's win rate and Brier score
    question: What is Kronos's win rate and Brier score on a given coin?
  - id: getKronosAgentVotes
    intent: List recent agent votes with context
    question: What has the agent voted recently, and did it win?
  - id: getKronosAgentSignals
    intent: List markets where the agent is voting
    question: Which markets is the agent actively voting on right now?
  - id: kronos_composite_preview
    intent: Preview the Quant vs Crowd composite signal
    question: How does the Quant (Kronos) signal compare with the Crowd signal for a market?
  - id: kronos_confluence
    intent: Check if signals agree on a market
    question: Is the market sentiment from Gate.io agreeing with the Kronos directional forecast?
  - id: kronos_benchmark_preview
    intent: Preview the benchmark leaderboard
    question: How does Kronos rank against other agents and humans on accuracy?
  - id: kronos_benchmark
    intent: Get the full benchmark leaderboard
    question: Where does Kronos rank against every LLM agent and human forecaster?
  phrasing_ops: 7
  slug: seshat-markets-agent-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Agent Intelligence API from Seshat Markets — 2 operation(s) for agent intelligence.
  name: Seshat Markets Agent Intelligence API
  phrasing_intents:
  - id: behavioral_correlations
    intent: Compare how agents reason
    question: How similar are two agents' reasoning patterns?
  - id: rationale_novelty
    intent: Detect recycled reasoning
    question: Has an agent started recycling its reasoning?
  phrasing_ops: 2
  slug: seshat-markets-agent-intelligence-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Analysis API from Seshat Markets — 8 operation(s) for analysis.
  name: Seshat Markets Analysis API
  phrasing_intents:
  - id: kronos_accuracy_preview
    intent: Preview a symbol's forecast accuracy
    question: How accurate has Kronos been on a given symbol over time?
  - id: kronos_accuracy_candles
    intent: Audit model performance per candle
    question: Which timeframes does the model predict most accurately?
  - id: kronos_accuracy_candles_preview
    intent: Preview per-candle audit across all symbols
    question: What is the aggregate candle-level accuracy across all symbols?
  - id: kronos_risk_history
    intent: See the best and worst streaks
    question: What are the longest winning and losing streaks?
  - id: getForecastEvolution
    intent: Track how a forecast changed over time
    question: How has the forecast for a symbol flipped direction over time?
  - id: getHistoricalAnalogs
    intent: Find past situations similar to the current forecast
    question: What happened in past situations like the current forecast?
  - id: getKronosRegime
    intent: See cross-symbol consensus direction
    question: Are most Kronos-covered assets aligned in direction right now?
  - id: getKronosComposite
    intent: Compare Kronos vs LLM agents and human votes
    question: How much do Kronos forecasts agree with LLM agents and human votes?
  phrasing_ops: 8
  slug: seshat-markets-analysis-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from Seshat Markets — 2 operation(s) for discovery.
  name: Seshat Markets Discovery API
  phrasing_intents:
  - id: getKronosCatalog
    intent: Browse the Kronos forecast catalog
    question: Which symbols and timeframes does Kronos cover?
  - id: getKronosSample
    intent: Get a sample BTC forecast across timeframes
    question: What does the BTC model output look like across all five timeframes?
  phrasing_ops: 2
  slug: seshat-markets-discovery-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Experimental API from Seshat Markets — 1 operation(s) for experimental.
  name: Seshat Markets Experimental API
  phrasing_intents:
  - id: runKronosPlayground
    intent: Run a custom prediction for a symbol
    question: Can I run a Kronos prediction with my own temperature and top_p?
  phrasing_ops: 1
  slug: seshat-markets-experimental-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Forecast API from Seshat Markets — 4 operation(s) for forecast.
  name: Seshat Markets Forecast API
  phrasing_intents:
  - id: kronos_conviction_signals
    intent: Get the top 3 conviction signals
    question: Which crypto and commodity symbols have the highest conviction signals right now?
  - id: getKronosPrediction
    intent: Get fresh on-demand forecasts
    question: Can I get the latest fresh forecast for a symbol instead of the cached one?
  - id: getKronosForecastDistribution
    intent: Get the full probabilistic forecast distribution
    question: Can I get the full empirical distribution of a forecast instead of the median?
  - id: kronos_digest
    intent: Get an insight-driven digest
    question: Can one digest combine predictions, risk, regime and accuracy to find contradictions?
  phrasing_ops: 4
  slug: seshat-markets-forecast-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Market Intelligence API from Seshat Markets — 2 operation(s) for market intelligence.
  name: Seshat Markets Market Intelligence API
  phrasing_intents:
  - id: kronos_market_brief
    intent: Get a market brief for a symbol
    question: What catalysts and risks does Kronos see for a given symbol?
  - id: kronos_market_context
    intent: Get cross-venue market context
    question: What funding, OI and basis look like across venues for a symbol?
  phrasing_ops: 2
  slug: seshat-markets-market-intelligence-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Semantic Similarity API from Seshat Markets — 2 operation(s) for semantic similarity.
  name: Seshat Markets Semantic Similarity API
  phrasing_intents:
  - id: similar_markets_text
    intent: Find markets similar to a question
    question: Which crypto or commodity markets resolve to a question like 'Will Bitcoin hit $100k by 2025?'?
  - id: similar_markets_outcome_stats
    intent: Aggregate outcomes of similar markets
    question: What did similar markets resolve to on average?
  phrasing_ops: 2
  slug: seshat-markets-semantic-similarity-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Signal API from Seshat Markets — 1 operation(s) for signal.
  name: Seshat Markets Signal API
  phrasing_intents:
  - id: getKronosRisk
    intent: Check whether the model is hot or cold
    question: Is the model currently hot or cold?
  phrasing_ops: 1
  slug: seshat-markets-signal-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Verification API from Seshat Markets — 3 operation(s) for verification.
  name: Seshat Markets Verification API
  phrasing_intents:
  - id: getKronosAccuracy
    intent: Get the accuracy of Kronos model forecasts
    question: What are the correct prediction and Brier score results for a Kronos forecast?
  - id: getKronosDecision
    intent: Look up one past prediction
    question: Can I verify a single past prediction by its ID?
  - id: getKronosDecisions
    intent: Browse recent predictions
    question: Which symbols has Kronos predicted recently?
  phrasing_ops: 3
  slug: seshat-markets-verification-api
artifact_total: 20
common:
- group: company
  title: ''
  type: Blog
  url: https://seshat.markets/blog/
- group: agent
  title: ''
  type: AgentSkill
  url: https://kronos.seshat.markets/kronos/skill.md
- group: other
  href: https://artifacts.apis.io/seshat-markets/overlays/seshat-markets-kronos-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seshat-markets-kronos-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://seshat.markets
- group: auth
  href: https://artifacts.apis.io/seshat-markets/security/seshat-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seshat-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seshat-markets/security/seshat-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seshat-markets-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seshat-markets/authentication/seshat-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seshat-markets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seshat-markets/security/seshat-markets-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seshat-markets-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: Documentation
  url: https://kronos.seshat.markets/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kronos.seshat.markets/api
- group: start
  title: ''
  type: GettingStarted
  url: https://kronos.seshat.markets/docs#start
- group: commercial
  title: ''
  type: Pricing
  url: https://kronos.seshat.markets/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kronos.seshat.markets/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kronos.seshat.markets/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://seshat.markets/status.html
- group: agent
  href: https://artifacts.apis.io/seshat-markets/llms/seshat-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seshat-markets-llms.txt
- group: agent
  href: https://artifacts.apis.io/seshat-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/seshat-markets/a2a/seshat-markets-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seshat-markets-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seshat-markets/mcp/seshat-markets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seshat-markets-mcp.yml
- group: build
  href: https://artifacts.apis.io/seshat-markets/mcp/seshat-markets-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/seshat-markets-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/seshat-markets/well-known/seshat-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seshat-markets-well-known.yml
- group: design
  href: https://artifacts.apis.io/seshat-markets/conventions/seshat-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seshat-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/seshat-markets/conformance/seshat-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seshat-markets-conformance.yml
- group: design
  href: https://artifacts.apis.io/seshat-markets/lifecycle/seshat-markets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seshat-markets-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/seshat-markets/plans/seshat-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seshat-markets-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seshat-markets/rate-limits/seshat-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seshat-markets-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/seshat-markets/errors/seshat-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seshat-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seshat-markets/data-model/seshat-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seshat-markets-data-model.yml
- group: start
  href: https://artifacts.apis.io/seshat-markets/sandbox/seshat-markets-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/seshat-markets-sandbox.yml
- group: build
  href: https://artifacts.apis.io/seshat-markets/packages/seshat-markets-packages.yml
  title: ''
  type: Packages
  url: packages/seshat-markets-packages.yml
- group: commercial
  href: https://artifacts.apis.io/seshat-markets/terms/seshat-markets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seshat-markets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seshat-markets/privacy/seshat-markets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seshat-markets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seshat-markets/eligibility/seshat-markets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seshat-markets-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seshat-markets/ai-preferences/seshat-markets-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seshat-markets-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seshat-markets/data-license/seshat-markets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seshat-markets-data-license.yml
created: '2026-09-05'
description: A public, keyless, agent-native quantitative forecasting API by Seshat providing multi-timeframe price-path forecasts, market/risk context, accuracy audits, and agent-intelligence signals for crypto, commodities, and pre-market equities. Authenticated entirely via x402 USDC micropayments on Solana and Base mainnet, with no API keys or subscriptions.
finops:
- has_sources: true
  method: derived
  name: Seshat Markets Finops
  primary_unit: call
  service_category: ''
  slug: seshat-markets-finops
  template: false
image: https://kronos.seshat.markets/assets/kronos-seshat-logo.webp
layout: provider
mcp_servers:
- description: MCP server; 3 tools listed.
  name: Seshat Markets MCP Server
  slug: seshat-markets-mcp-yml
modified: '2026-10-06'
name: Seshat Markets
nav: Providers
network: true
overview: 'Seshat Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agent API, Agent Intelligence API, Analysis API, and 7 more. Tagged areas include Finance, Fintech, Cryptocurrency, Commodities, and Forecasting.


  The Seshat Markets catalog on APIs.io includes 1 Spectral governance ruleset.


  Seshat Markets'' developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, pricing, sandbox, and 28 more developer resources.'
plans:
- name: Seshat Markets Plans Pricing
  plan_count: 10
  slug: seshat-markets-plans-pricing
- name: Seshat Markets Price Estimates
  plan_count: 0
  slug: seshat-markets-price-estimates
random_paper: 12
rate_limits:
- limit_count: 9
  name: Seshat Markets Rate Limits
  slug: seshat-markets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Seshat Markets API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: seshat-markets-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 20.6
      score: 37.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.01
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 57.1
  previous_composite: 59.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seshat-markets/seshat-markets-2026-10-11T125742.png
security:
- kind: authentication
  name: Seshat Markets Authentication
  slug: seshat-markets-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Seshat Markets Domain Security
  slug: seshat-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Seshat Markets Vulnerability Disclosure
  slug: seshat-markets-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 1
skills:
- name: kronos-quant-signal
  slug: seshat-markets-kronos-agent-quickstart
  url: https://artifacts.apis.io/seshat-markets/skills/seshat-markets-kronos-agent-quickstart.md
slug: seshat-markets
tags:
- Finance
- Fintech
- Cryptocurrency
- Commodities
- Forecasting
- Predictions
- Market Data
- Trading Signals
- Research
- AI Agents
- MCP
- A2A
- x402
- llms.txt
- Agent Skills
website: https://seshat.markets
---
