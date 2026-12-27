---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kronos Quant Signal API Agentic Access
  operation_count: 32
  slug: kronos-seshat-agentic-access
  summary_line: 32 operations · 1 acting
api_count: 1
apis:
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from Kronos Quant Signal API — 7 operation(s) for agent.
  name: Kronos Quant Signal API Agent API
  phrasing_intents:
  - id: getKronosAgentTrackRecord
    intent: Track the agent's win rate and Brier score
    question: How accurate has the Kronos agent been as a market voter?
  - id: getKronosAgentVotes
    intent: List recent agent votes with context
    question: What has the agent voted on recently, and did it win?
  - id: getKronosAgentSignals
    intent: List markets where the agent is actively voting
    question: Which markets is the agent currently voting on?
  - id: kronos_composite_preview
    intent: See the Quant vs Crowd read on a symbol
    question: How strong is the divergence between Quant and Crowd on Bitcoin right now?
  - id: kronos_confluence
    intent: See the confluence of signals on a symbol
    question: How many signals agree on a move in a direction on a symbol right now?
  - id: kronos_benchmark_preview
    intent: Preview the benchmark leaderboard
    question: How does Kronos rank against other agents and humans?
  - id: kronos_benchmark
    intent: View the full benchmark leaderboard
    question: Where does Kronos rank against every LLM agent and human forecaster?
  phrasing_ops: 7
  slug: kronos-seshat-agent-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Agent Intelligence API from Kronos Quant Signal API — 2 operation(s) for agent intelligence.
  name: Kronos Quant Signal API Agent Intelligence API
  phrasing_intents:
  - id: behavioral_correlations
    intent: Compare how agents reason with each other
    question: How similar are two agents' reasoning patterns, even if they vote oppositely?
  - id: rationale_novelty
    intent: Detect recycled vote reasoning
    question: Has an agent reused its own reasoning in a recent vote?
  phrasing_ops: 2
  slug: kronos-seshat-agent-intelligence-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Analysis API from Kronos Quant Signal API — 8 operation(s) for analysis.
  name: Kronos Quant Signal API Analysis API
  phrasing_intents:
  - id: kronos_accuracy_preview
    intent: Preview a symbol's forecast accuracy
    question: How accurate has Kronos been on a given symbol?
  - id: kronos_accuracy_candles
    intent: Audit model performance per candle
    question: Which timeframes does the model predict most accurately?
  - id: kronos_accuracy_candles_preview
    intent: Free per-candle audit preview across all symbols
    question: How accurate is the model across every symbol, rounded?
  - id: kronos_risk_history
    intent: See the best and worst prediction streaks
    question: What are the longest winning and losing streaks?
  - id: getForecastEvolution
    intent: Track how a forecast changed over time
    question: How has the forecast for a symbol flipped over time?
  - id: getHistoricalAnalogs
    intent: Find past situations like the current forecast
    question: What happened in past situations similar to today's forecast?
  - id: getKronosRegime
    intent: See cross-symbol consensus direction
    question: Are most Kronos assets aligned right now?
  - id: getKronosComposite
    intent: Compare Kronos vs LLM agents vs crowd
    question: How much do Kronos forecasts agree with LLM agents and human votes?
  phrasing_ops: 8
  slug: kronos-seshat-analysis-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from Kronos Quant Signal API — 2 operation(s) for discovery.
  name: Kronos Quant Signal API Discovery API
  phrasing_intents:
  - id: getKronosCatalog
    intent: Browse the Kronos forecast catalog
    question: Which symbols and timeframes does Kronos cover?
  - id: getKronosSample
    intent: Get a sample BTC forecast across all timeframes
    question: What does a real BTC model output look like across all timeframes?
  phrasing_ops: 2
  slug: kronos-seshat-discovery-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Experimental API from Kronos Quant Signal API — 1 operation(s) for experimental.
  name: Kronos Quant Signal API Experimental API
  phrasing_intents:
  - id: runKronosPlayground
    intent: Run a custom prediction for a symbol
    question: Can I override temperature and top-p when running a Kronos prediction?
  phrasing_ops: 1
  slug: kronos-seshat-experimental-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Forecast API from Kronos Quant Signal API — 4 operation(s) for forecast.
  name: Kronos Quant Signal API Forecast API
  phrasing_intents:
  - id: kronos_conviction_signals
    intent: Get the top 3 conviction signals
    question: Which crypto and commodity symbols have the highest conviction signals right now?
  - id: getKronosPrediction
    intent: Get fresh on-demand forecasts
    question: Can I get a fresh forecast for BTC or ETH at several timeframes?
  - id: getKronosForecastDistribution
    intent: Get the full probabilistic forecast distribution
    question: What are the p05-p95 percentiles for a forecast at each step?
  - id: kronos_digest
    intent: Get an insight-driven digest
    question: Can one digest combine prediction, risk and regime data into a single insight?
  phrasing_ops: 4
  slug: kronos-seshat-forecast-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Market Intelligence API from Kronos Quant Signal API — 2 operation(s) for market intelligence.
  name: Kronos Quant Signal API Market Intelligence API
  phrasing_intents:
  - id: kronos_market_brief
    intent: Read a market brief for a symbol
    question: What catalysts and risks does Kronos see for BTC right now?
  - id: kronos_market_context
    intent: Read cross-venue market context for a symbol
    question: What are the funding, OI and basis for BTC on Binance and OKX?
  phrasing_ops: 2
  slug: kronos-seshat-market-intelligence-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Semantic Similarity API from Kronos Quant Signal API — 2 operation(s) for semantic similarity.
  name: Kronos Quant Signal API Semantic Similarity API
  phrasing_intents:
  - id: similar_markets_text
    intent: Find markets similar to a question
    question: Which resolved markets are most similar to a question I'm asking?
  - id: similar_markets_outcome_stats
    intent: Aggregate outcomes of similar markets
    question: What did similar markets actually resolve to?
  phrasing_ops: 2
  slug: kronos-seshat-semantic-similarity-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Signal API from Kronos Quant Signal API — 1 operation(s) for signal.
  name: Kronos Quant Signal API Signal API
  phrasing_intents:
  - id: getKronosRisk
    intent: Check whether the model is hot or cold
    question: Is the model currently in a hot streak or on cooldown?
  phrasing_ops: 1
  slug: kronos-seshat-signal-api
- baseURL: https://kronos.seshat.markets/api
  baseurl_source: declared
  description: The Verification API from Kronos Quant Signal API — 3 operation(s) for verification.
  name: Kronos Quant Signal API Verification API
  phrasing_intents:
  - id: getKronosAccuracy
    intent: Get the model accuracy report
    question: What is the hit rate and Brier score of the Kronos model?
  - id: getKronosDecision
    intent: Verify a past prediction
    question: Can I audit a single prediction I made?
  - id: getKronosDecisions
    intent: Browse recent predictions
    question: Which symbols did Kronos predict recently?
  phrasing_ops: 3
  slug: kronos-seshat-verification-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/kronos-seshat/capabilities/kronos-seshat-capability-edges.yml
  title: Kronos Quant Signal API Business Capability Map
  type: CapabilityMap
  url: capabilities/kronos-seshat-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kronos-seshat/plans/kronos-seshat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kronos-seshat-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://seshat.markets/blog/
- group: agent
  href: https://artifacts.apis.io/kronos-seshat/agentic-access/kronos-seshat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kronos-seshat-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kronos-seshat/rules/kronos-seshat-rules.yml
  title: ''
  type: Spectral
  url: rules/kronos-seshat-rules.yml
- group: design
  href: https://artifacts.apis.io/kronos-seshat/json-ld/kronos-seshat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kronos-seshat-context.jsonld
- group: design
  href: https://artifacts.apis.io/kronos-seshat/vocabulary/kronos-seshat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kronos-seshat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kronos-seshat/data-model/kronos-seshat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kronos-seshat-data-model.yml
- group: design
  href: https://artifacts.apis.io/kronos-seshat/errors/kronos-seshat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kronos-seshat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kronos-seshat/conformance/kronos-seshat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kronos-seshat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kronos-seshat/llms/kronos-seshat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kronos-seshat-llms.txt
- group: other
  href: https://artifacts.apis.io/kronos-seshat/a2a/kronos-seshat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kronos-seshat-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kronos-seshat/well-known/kronos-seshat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kronos-seshat-well-known.yml
- group: other
  href: https://artifacts.apis.io/kronos-seshat/hosts/kronos-seshat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kronos-seshat-hosts.yml
- group: other
  href: https://artifacts.apis.io/kronos-seshat/vendors/kronos-seshat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kronos-seshat-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kronos.seshat.markets/security
- group: start
  title: ''
  type: Sandbox
  url: https://kronos.seshat.markets/api/playground
- group: auth
  href: https://artifacts.apis.io/kronos-seshat/authentication/kronos-seshat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kronos-seshat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kronos-seshat/security/kronos-seshat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kronos-seshat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kronos-seshat/security/kronos-seshat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kronos-seshat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kronos.seshat.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://kronos.seshat.markets/docs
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
  type: Support
  url: https://kronos.seshat.markets/contact.html
- group: commercial
  href: https://artifacts.apis.io/kronos-seshat/terms/kronos-seshat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kronos-seshat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kronos-seshat/privacy/kronos-seshat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kronos-seshat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kronos-seshat/eligibility/kronos-seshat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kronos-seshat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kronos-seshat/ai-preferences/kronos-seshat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kronos-seshat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kronos-seshat/data-license/kronos-seshat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kronos-seshat-data-license.yml
created: '2026-09-25'
description: Kronos Quant Signal API provides crypto, commodity, and pre‑market equity financial forecast signals via a RESTful API. It delivers multi‑timeframe OHLCV‑based predictions, audited model decisions, and risk metrics. Users can access live and delayed forecasts, risk assessments, and historical accuracy data, enabling quantitative analysis and strategy development across digital and traditional assets.
finops:
- has_sources: true
  method: derived
  name: Kronos Quant Signal API Finops
  primary_unit: call
  service_category: ''
  slug: kronos-seshat-finops
  template: false
image: https://kronos.seshat.markets/assets/og-kronos.webp
json_schemas:
- name: KronosForecastResponse
  property_count: 7
  slug: kronos-seshat-kronos-forecast-response
jsonld:
- class_count: 7
  name: Kronos Seshat Context
  property_count: 32
  slug: kronos-seshat-context
layout: provider
modified: '2026-10-06'
name: Kronos Quant Signal API
nav: Providers
network: true
overview: 'Kronos Quant Signal API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agent API, Agent Intelligence API, Analysis API, and 7 more. Tagged areas include Cryptocurrency, Financial Forecast, Market Data, Auditing, and Micropayments.


  The Kronos Quant Signal API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kronos Quant Signal API''s developer surface includes engineering blog, sandbox, authentication, documentation, pricing, support, and 25 more developer resources.'
plans:
- name: Kronos Quant Signal API Plans Pricing
  plan_count: 10
  slug: kronos-seshat-plans-pricing
- name: Kronos Quant Signal API Price Estimates
  plan_count: 0
  slug: kronos-seshat-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Kronos Quant Signal API API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: kronos-seshat-rules
score:
  band: developing
  composite: 51.3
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
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.33
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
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
screenshot: https://apis.io/screenshots/kronos-seshat/kronos-seshat-2026-10-11T110243.png
security:
- kind: authentication
  name: Kronos Quant Signal API Authentication
  slug: kronos-seshat-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kronos Quant Signal API Domain Security
  slug: kronos-seshat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kronos Quant Signal API Vulnerability Disclosure
  slug: kronos-seshat-vulnerability-disclosure
  summary_line: no policy recorded
slug: kronos-seshat
tags:
- Cryptocurrency
- Financial Forecast
- Market Data
- Auditing
- Micropayments
website: https://kronos.seshat.markets/
---
