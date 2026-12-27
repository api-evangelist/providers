---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 1
  name: Foresea Agentic Access
  operation_count: 141
  slug: foresea-ink-agentic-access
  summary_line: 141 operations · 61 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Agent API from Foresea — 1 operation(s) for agent.
  name: Foresea Agent API
  slug: foresea-ink-agent-api
- description: 'Autonomous analysis: orchestrate market fetch, evidence, forecast, edge, and custom skills into one report.'
  name: Foresea Agents API
  slug: foresea-ink-agents-api
- description: The Analytics API from Foresea — 1 operation(s) for analytics.
  name: Foresea Analytics API
  slug: foresea-ink-analytics-api
- description: The Auth API from Foresea — 11 operation(s) for auth.
  name: Foresea Auth API
  slug: foresea-ink-auth-api
- description: The Autonomous Twin API from Foresea — 13 operation(s) for autonomous twin.
  name: Foresea Autonomous Twin API
  slug: foresea-ink-autonomous-twin-api
- description: The Feed API from Foresea — 2 operation(s) for feed.
  name: Foresea Feed API
  slug: foresea-ink-feed-api
- description: Run forecast and market-edge analysis for binary, multiple-choice, numeric, and date questions.
  name: Foresea Inference API
  slug: foresea-ink-inference-api
- description: The Kite Connect API from Foresea — 2 operation(s) for kite connect.
  name: Foresea Kite Connect API
  slug: foresea-ink-kite-connect-api
- description: The Kite Personal API from Foresea — 2 operation(s) for kite personal.
  name: Foresea Kite Personal API
  slug: foresea-ink-kite-personal-api
- description: 'Per-user RAG knowledge base: ingest documents and retrieve them as evidence.'
  name: Foresea Knowledge API
  slug: foresea-ink-knowledge-api
- description: Fetch live prices from prediction-market venues (Polymarket, Kalshi).
  name: Foresea Markets API
  slug: foresea-ink-markets-api
- description: The Model Providers API from Foresea — 3 operation(s) for model providers.
  name: Foresea Model Providers API
  slug: foresea-ink-model-providers-api
- description: The Predict API from Foresea — 1 operation(s) for predict.
  name: Foresea Predict API
  slug: foresea-ink-predict-api
- description: Health and liveness checks.
  name: Foresea System API
  slug: foresea-ink-system-api
- description: Preview and submit guarded prediction-market orders for authenticated users.
  name: Foresea Trading API
  slug: foresea-ink-trading-api
- description: The Venue APIs API from Foresea — 5 operation(s) for venue apis.
  name: Foresea Venue APIs API
  slug: foresea-ink-venue-apis-api
- description: The Webhooks API from Foresea — 3 operation(s) for webhooks.
  name: Foresea Webhooks API
  slug: foresea-ink-webhooks-api
artifact_total: 60
common:
- group: other
  href: https://artifacts.apis.io/foresea-ink/capabilities/foresea-ink-capability-edges.yml
  title: Foresea Business Capability Map
  type: CapabilityMap
  url: capabilities/foresea-ink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/foresea-ink/agentic-access/foresea-ink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foresea-ink-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/foresea-ink/rate-limits/foresea-ink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foresea-ink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/rules/foresea-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/foresea-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/json-ld/foresea-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foresea-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/foresea-ink/vocabulary/foresea-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foresea-ink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/data-model/foresea-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foresea-ink-data-model.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/conventions/foresea-ink-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/foresea-ink-conventions.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/conventions/foresea-ink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foresea-ink-conventions.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/errors/foresea-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foresea-ink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foresea-ink/conformance/foresea-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foresea-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foresea-ink/llms/foresea-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foresea-ink-llms.txt
- group: agent
  href: https://artifacts.apis.io/foresea-ink/mcp/foresea-ink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foresea-ink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foresea-ink/well-known/foresea-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foresea-ink-well-known.yml
- group: other
  href: https://artifacts.apis.io/foresea-ink/hosts/foresea-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foresea-ink-hosts.yml
- group: auth
  href: https://artifacts.apis.io/foresea-ink/security/foresea-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foresea-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foresea.ink/
- group: docs
  title: ''
  type: Documentation
  url: https://foresea.ink/docs
- group: docs
  title: ''
  type: APIReference
  url: https://foresea.ink/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://foresea.ink/agents
created: '2026-11-08'
description: Foresea provides an intelligence layer for prediction markets, delivering forecasts, evidence, rationales, and market-price gap signals. It enables users to turn market questions into actionable forecasts, supporting data-driven decision making across business and research contexts.
image: https://foresea.ink/static/foresea-share-card.svg
json_schemas:
- name: AgentAnalyzeRequest
  property_count: 38
  slug: foresea-ink-agent-analyze-request
- name: AgentReport
  property_count: 30
  slug: foresea-ink-agent-report
- name: AnalyticsEventRequest
  property_count: 3
  slug: foresea-ink-analytics-event-request
- name: AnalyticsEventSummary
  property_count: 8
  slug: foresea-ink-analytics-event-summary
- name: AnalyticsSummary
  property_count: 5
  slug: foresea-ink-analytics-summary
- name: AuthMeResponse
  property_count: 4
  slug: foresea-ink-auth-me-response
- name: BatchForecastRequest
  property_count: 2
  slug: foresea-ink-batch-forecast-request
- name: BenchmarkRequest
  property_count: 2
  slug: foresea-ink-benchmark-request
- name: DebateRequest
  property_count: 5
  slug: foresea-ink-debate-request
- name: FavoriteMarket
  property_count: 10
  slug: foresea-ink-favorite-market
- name: FeedbackRequest
  property_count: 4
  slug: foresea-ink-feedback-request
- name: GitHubAuthRequest
  property_count: 2
  slug: foresea-ink-git-hub-auth-request
- name: MandateApprovalRequest
  property_count: 2
  slug: foresea-ink-mandate-approval-request
- name: MandateDraftRequest
  property_count: 11
  slug: foresea-ink-mandate-draft-request
- name: MandateRevisionRequest
  property_count: 11
  slug: foresea-ink-mandate-revision-request
- name: MandateTransitionRequest
  property_count: 1
  slug: foresea-ink-mandate-transition-request
- name: MarketQuote
  property_count: 31
  slug: foresea-ink-market-quote
- name: OpeningConfirmation
  property_count: 3
  slug: foresea-ink-opening-confirmation
- name: OperatorPauseRequest
  property_count: 3
  slug: foresea-ink-operator-pause-request
- name: PersonalLedgerEntry
  property_count: 11
  slug: foresea-ink-personal-ledger-entry
- name: PredictRequest
  property_count: 44
  slug: foresea-ink-predict-request
- name: PredictResponse
  property_count: 19
  slug: foresea-ink-predict-response
- name: RagIngestRequest
  property_count: 4
  slug: foresea-ink-rag-ingest-request
- name: RagSearchResult
  property_count: 5
  slug: foresea-ink-rag-search-result
- name: RegisterRequest
  property_count: 3
  slug: foresea-ink-register-request
- name: SaveUserModelProviderRequest
  property_count: 3
  slug: foresea-ink-save-user-model-provider-request
- name: SessionResponse
  property_count: 5
  slug: foresea-ink-session-response
- name: SharedForecastRequest
  property_count: 12
  slug: foresea-ink-shared-forecast-request
- name: TestUserModelProviderRequest
  property_count: 3
  slug: foresea-ink-test-user-model-provider-request
- name: TestUserModelProviderResponse
  property_count: 6
  slug: foresea-ink-test-user-model-provider-response
- name: TradeRunCreateRequest
  property_count: 28
  slug: foresea-ink-trade-run-create-request
- name: UserModelProviderStatus
  property_count: 13
  slug: foresea-ink-user-model-provider-status
- name: UserModelProvidersResponse
  property_count: 2
  slug: foresea-ink-user-model-providers-response
- name: VenueActionRequest
  property_count: 5
  slug: foresea-ink-venue-action-request
- name: VenueRequest
  property_count: 2
  slug: foresea-ink-venue-request
- name: WebhookSubscribeRequest
  property_count: 3
  slug: foresea-ink-webhook-subscribe-request
- name: WebhookSubscribeResponse
  property_count: 8
  slug: foresea-ink-webhook-subscribe-response
jsonld:
- class_count: 105
  name: Foresea Ink Context
  property_count: 379
  slug: foresea-ink-context
layout: provider
mcp_servers:
- description: Remote MCP server at foresea.ink.
  name: Foresea MCP Server
  slug: foresea-ink-mcp-yml
modified: '2026-11-08'
name: Foresea
nav: Providers
network: true
overview: 'Foresea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agent API, Agents API, Analytics API, and 14 more. Tagged areas include Prediction-Market, Intelligence, Forecasting, Data Analytics, and Business.


  The Foresea catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foresea''s developer surface includes documentation, API reference, getting-started guide, and 17 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 2
  name: Foresea Rate Limits
  slug: foresea-ink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Foresea API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 10
  slug: foresea-ink-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/foresea-ink/foresea-ink-2026-12-08T210423.png
security:
- kind: domain-security
  name: Foresea Domain Security
  slug: foresea-ink-domain-security
  summary_line: TLSv1.3
slug: foresea-ink
tags:
- Prediction-Market
- Intelligence
- Forecasting
- Data Analytics
- Business
website: https://foresea.ink/
---
