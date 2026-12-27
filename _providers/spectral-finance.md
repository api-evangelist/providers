---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Spectral Labs Agentic Access
  operation_count: 38
  slug: spectral-finance-agentic-access
  summary_line: 38 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public, unauthenticated, read-only Model Context Protocol server over stateless Streamable HTTP. Its tools list instruments with live spot prices, return detail for a single instrument, answer natural
  name: The Grid MCP Server
  slug: mcp
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the chat completions endpoint is fully OpenAI-compatible. It works identically to OpenAI''s /v1/chat/completions -- same request '
  name: 'Spectral Labs Consumption: Chat Completions API'
  slug: spectral-finance-consumption-chat-completions-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the messages endpoint is Anthropic Messages API compatible, so an existing Anthropic SDK client can target The Grid by changing '
  name: 'Spectral Labs Consumption: Messages API'
  slug: spectral-finance-consumption-messages-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the models endpoint returns all available Grid instruments. Current instruments: text-standard, text-prime, text-max, code-stand'
  name: 'Spectral Labs Consumption: Models API'
  slug: spectral-finance-consumption-models-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the responses endpoint implements OpenAI's /v1/responses contract. Same request body, same response shape, same SDK. Requests ar
  name: 'Spectral Labs Consumption: Responses API'
  slug: spectral-finance-consumption-responses-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the usage endpoints return per-request receipts and aggregated spend for the calling account, including token counts, timing (ti
  name: 'Spectral Labs Consumption: Usage API'
  slug: spectral-finance-consumption-usage-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- credential endpoints create and revoke the two key types: consumption API keys for inference on the Consumption API, and Ed25519'
  name: 'Spectral Labs Platform: Credentials API'
  slug: spectral-finance-platform-credentials-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- the Platform API is the account control plane. OAuth 2.0 device flow login (RFC 8628), token refresh and revocation (RFC 7009), '
  name: 'Spectral Labs Platform: OAuth API'
  slug: spectral-finance-platform-oauth-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- account endpoints return balances for Trading Accounts (Units eligible for resale), Consumption Accounts (Units locked for API i
  name: 'Spectral Labs Trading: Accounts API'
  slug: spectral-finance-trading-accounts-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- instruments are standardized contracts that define minimum quality guarantees for inference. Current instruments: Text Standard,'
  name: 'Spectral Labs Trading: Instruments API'
  slug: spectral-finance-trading-instruments-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- market endpoints return information about active trading markets, including real-time order book depth, market statistics, ticke
  name: 'Spectral Labs Trading: Markets API'
  slug: spectral-finance-trading-markets-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- order endpoints manage buy and sell orders on the central limit order book. Market orders fill immediately at best available pri
  name: 'Spectral Labs Trading: Orders API'
  slug: spectral-finance-trading-orders-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- trade endpoints return completed trade records where Units of an Instrument changed hands at a market-determined price.
  name: 'Spectral Labs Trading: Trades API'
  slug: spectral-finance-trading-trades-api
- baseURL: https://api.thegrid.ai/v1
  baseurl_source: declared
  description: 'On The Grid (thegrid.ai) -- a real-time spot market for AI inference -- transfer endpoints move Units between your Trading Account and Consumption Account. Units in the Consumption Account are locked '
  name: 'Spectral Labs Trading: Transfers API'
  slug: spectral-finance-trading-transfers-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/spectral-finance/llms/spectral-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectral-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/spectral-finance/agentic-access/spectral-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spectral-finance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spectral-finance/rate-limits/spectral-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spectral-finance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spectral-finance/plans/spectral-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spectral-finance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/rules/spectral-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/spectral-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/json-ld/spectral-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spectral-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/spectral-finance/vocabulary/spectral-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spectral-finance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spectral-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/data-model/spectral-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spectral-finance-data-model.yml
- group: build
  href: https://artifacts.apis.io/spectral-finance/cli/spectral-finance-cli.yml
  title: ''
  type: CLI
  url: cli/spectral-finance-cli.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/conventions/spectral-finance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spectral-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/conventions/spectral-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spectral-finance-conventions.yml
- group: operate
  href: https://artifacts.apis.io/spectral-finance/lifecycle/spectral-finance-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/spectral-finance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/lifecycle/spectral-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spectral-finance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/errors/spectral-finance-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectral-finance-error-codes.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/errors/spectral-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectral-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spectral-finance/conformance/spectral-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spectral-finance-conformance.yml
- group: other
  href: https://artifacts.apis.io/spectral-finance/overlays/spectral-finance-the-grid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spectral-finance-the-grid-overlay.yaml
- group: build
  href: https://artifacts.apis.io/spectral-finance/mcp/spectral-finance-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/spectral-finance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spectral-finance/mcp/spectral-finance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spectral-finance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spectral-finance/well-known/spectral-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectral-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/spectral-finance/hosts/spectral-finance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spectral-finance-hosts.yml
- group: build
  href: https://artifacts.apis.io/spectral-finance/integrations/spectral-finance-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spectral-finance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spectral-finance/vendors/spectral-finance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spectral-finance-vendors.yml
- group: build
  href: https://artifacts.apis.io/spectral-finance/packages/spectral-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/spectral-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/spectral-finance/packages/spectral-finance-packages.yml
  title: ''
  type: Packages
  url: packages/spectral-finance-packages.yml
- group: auth
  href: https://artifacts.apis.io/spectral-finance/authentication/spectral-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spectral-finance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spectral-finance/scopes/spectral-finance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spectral-finance-scopes.yml
- group: auth
  href: https://artifacts.apis.io/spectral-finance/security/spectral-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectral-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spectrallabs.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://thegrid.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://thegrid.ai/docs/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://thegrid.ai/docs/start-here/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://thegrid.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.thegrid.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://thegrid.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thegrid.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thegrid.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/the-gridai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spectral-Finance
- group: company
  title: ''
  type: Twitter
  url: https://x.com/The_GridAI
- group: company
  title: ''
  type: About
  url: https://thegrid.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thegrid.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.thegrid.ai/
created: '2026-12-23'
description: 'Spectral Labs (formerly Spectral Finance, the team behind the MACRO onchain credit score and the partner.spectral.finance Web3 credit-score dashboard; legal entity Spectral Labs, website copyright Boltzmann Ltd) builds infrastructure for the agentic economy. Its product is The Grid (thegrid.ai, operated by Grid Markets LLC), a real-time spot market for AI inference: developers pick a standardized instrument such as text-prime, code-prime or agent-standard, and The Grid benchmarks qualifying models against a published quality specification and routes each request to the cheapest qualifying supplier on a live order book. It exposes an OpenAI- and Anthropic-compatible Consumption API, a Trading API for orders, market data and token resale, a Platform API for OAuth device login and key management, a public read-only MCP server, and a CLI/TypeScript SDK.'
image: https://thegrid.ai/favicon.ico
json_schemas:
- name: ChatCompletionsRequest
  property_count: 35
  slug: spectral-finance-chat-completions-request
- name: ConsumptionAccount
  property_count: 20
  slug: spectral-finance-consumption-account
- name: Order
  property_count: 23
  slug: spectral-finance-order
- name: UsageListResponse
  property_count: 2
  slug: spectral-finance-usage-list-response
- name: UsageResponse
  property_count: 10
  slug: spectral-finance-usage-response
- name: UsageSummaryResponse
  property_count: 5
  slug: spectral-finance-usage-summary-response
jsonld:
- class_count: 57
  name: Spectral Finance Context
  property_count: 179
  slug: spectral-finance-context
layout: provider
mcp_servers:
- description: Remote MCP server at thegrid.ai over streamable HTTP; 4 tools listed.
  name: Spectral Labs MCP Server
  slug: thegrid
modified: '2026-12-23'
name: Spectral Labs
nav: Providers
network: true
overview: 'Spectral Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Consumption: Chat Completions API, Consumption: Messages API, Consumption: Models API, and 11 more. Tagged areas include Company, Artificial Intelligence, Inference, LLM, and Marketplace.


  The Spectral Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spectral Labs'' developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Spectral Labs Plans Pricing
  plan_count: 2
  slug: spectral-finance-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 7
  name: Spectral Labs Rate Limits
  slug: spectral-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Spectral Labs API Rules
  rule_count: 73
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 6
  slug: spectral-finance-rules
scopes:
- name: Spectral Labs Scopes
  scope_count: 7
  slug: spectral-finance-scopes
  summary_line: 7 scopes · x-deviceAuthorization
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 72.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spectral Labs Authentication
  slug: spectral-finance-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Spectral Labs Domain Security
  slug: spectral-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: spectral-finance-monitor-usage
  slug: spectral-finance-monitor-usage
  url: https://artifacts.apis.io/spectral-finance/skills/spectral-finance-monitor-usage.md
- name: spectral-finance-run-inference
  slug: spectral-finance-run-inference
  url: https://artifacts.apis.io/spectral-finance/skills/spectral-finance-run-inference.md
- name: spectral-finance-self-provision-api-key
  slug: spectral-finance-self-provision-api-key
  url: https://artifacts.apis.io/spectral-finance/skills/spectral-finance-self-provision-api-key.md
- name: spectral-finance-trade-inference-tokens
  slug: spectral-finance-trade-inference-tokens
  url: https://artifacts.apis.io/spectral-finance/skills/spectral-finance-trade-inference-tokens.md
slug: spectral-finance
tags:
- Company
- Artificial Intelligence
- Inference
- LLM
- Marketplace
- Trading
- OpenAI-Compatible
- MCP
- Agents
- Web3
website: https://www.spectrallabs.xyz/
---
