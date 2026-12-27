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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Blockmetric Agentic Access
  operation_count: 77
  slug: blockmetric-io-agentic-access
  summary_line: 77 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) exposing Blockmetric crypto derivatives data as read-only tools for AI assistants; works without a key on keyless limits or with a Bearer API key on plan limits. Al
  name: Blockmetric MCP Server
  slug: blockmetric-mcp-server
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: Liquidations that happened (feed, totals) and where they would happen (liquidation map and heatmap from real positions).
  name: Blockmetric Liquidations API
  slug: blockmetric-io-liquidations-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: Prices, funding, open interest and positioning across Hyperliquid and the enabled exchanges (see meta.sources).
  name: Blockmetric Markets API
  slug: blockmetric-io-markets-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: Coverage, freshness and status.
  name: Blockmetric Meta API
  slug: blockmetric-io-meta-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: Order book liquidity and walls, taker flow (CVD, by print size, whales), volume profile and the large-trade tape from Hyperliquid and the enabled exchanges.
  name: Blockmetric Order flow API
  slug: blockmetric-io-order-flow-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: 'Risk radar events: whale moves, big liquidations, cascades, funding extremes, exploits, depegs.'
  name: Blockmetric Radar API
  slug: blockmetric-io-radar-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: 'Push delivery: the Server-Sent Events stream (Desk: events and liquidations; Business: every channel) and signed webhooks (Desk and Business). Every plan reads real-time data; this tag is about push.'
  name: Blockmetric Realtime API
  slug: blockmetric-io-realtime-api
- baseURL: https://api.blockmetric.io/v1
  baseurl_source: declared
  description: 'Tracked Hyperliquid wallets: largest positions, leaderboard, position changes, wallet detail.'
  name: Blockmetric Whales API
  slug: blockmetric-io-whales-api
artifact_total: 27
asyncapis:
- description: ''
  name: Blockmetric Io Webhooks
  slug: blockmetric-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/blockmetric-io/agentic-access/blockmetric-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockmetric-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blockmetric-io/rate-limits/blockmetric-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockmetric-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blockmetric-io/plans/blockmetric-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockmetric-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/rules/blockmetric-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blockmetric-io-rules.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/json-ld/blockmetric-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blockmetric-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/blockmetric-io/vocabulary/blockmetric-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blockmetric-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blockmetric-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/asyncapi/blockmetric-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blockmetric-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/data-model/blockmetric-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockmetric-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/components/blockmetric-io-components.yml
  title: ''
  type: Components
  url: components/blockmetric-io-components.yml
- group: build
  href: https://artifacts.apis.io/blockmetric-io/cli/blockmetric-io-cli.yml
  title: ''
  type: CLI
  url: cli/blockmetric-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/blockmetric-io/changelog/blockmetric-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blockmetric-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/conventions/blockmetric-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockmetric-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blockmetric-io/security/blockmetric-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blockmetric-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://blockmetric.io/docs/api.md
- group: design
  href: https://artifacts.apis.io/blockmetric-io/lifecycle/blockmetric-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockmetric-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/errors/blockmetric-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockmetric-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockmetric-io/conformance/blockmetric-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockmetric-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blockmetric-io/llms/blockmetric-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockmetric-io-llms.txt
- group: build
  href: https://artifacts.apis.io/blockmetric-io/mcp/blockmetric-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blockmetric-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blockmetric-io/mcp/blockmetric-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blockmetric-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/blockmetric-io/well-known/blockmetric-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blockmetric-io-security.txt
- group: agent
  href: https://artifacts.apis.io/blockmetric-io/well-known/blockmetric-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockmetric-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockmetric-io/hosts/blockmetric-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blockmetric-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/blockmetric-io/integrations/blockmetric-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blockmetric-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blockmetric-io/vendors/blockmetric-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blockmetric-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/blockmetric-io/packages/blockmetric-io-packages.yml
  title: ''
  type: SDKs
  url: packages/blockmetric-io-packages.yml
- group: build
  href: https://artifacts.apis.io/blockmetric-io/packages/blockmetric-io-packages.yml
  title: ''
  type: Packages
  url: packages/blockmetric-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://blockmetric.io/status
- group: auth
  href: https://artifacts.apis.io/blockmetric-io/authentication/blockmetric-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockmetric-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://blockmetric.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blockmetric.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://blockmetric.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://blockmetric.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://blockmetric.io/pricing
- group: commercial
  title: API pricing
  type: Pricing
  url: https://blockmetric.io/pricing/api
- group: operate
  title: ''
  type: Support
  url: https://blockmetric.io/help
- group: company
  title: ''
  type: Blog
  url: https://blockmetric.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockmetric.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockmetric.io/privacy
- group: company
  title: ''
  type: About
  url: https://blockmetric.io/about
- group: build
  title: ''
  type: Postman
  url: https://blockmetric.io/developers/downloads/blockmetric.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/blockmetric-io/security/blockmetric-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blockmetric-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blockmetric-io/security/blockmetric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockmetric-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blockmetric.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://blockmetric.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://blockmetric.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://blockmetric.io/privacy
created: '2026-12-24'
description: Blockmetric is an independent crypto derivatives data company, operated by Pilecode US LLC (Dover, Delaware), covering Binance, Bybit, Hyperliquid, Lighter, dYdX, GMX, Gate, HTX, KuCoin, Aster and Bitget. It publishes liquidation heatmaps built from the liquidation prices of real on-chain positions, live liquidations, open interest, funding, long/short ratios, order flow, whale positions, exchange flows and security incidents. Developers reach the data through a read-only REST API described in OpenAPI 3.1, a live Server-Sent Events / WebSocket stream, signed webhooks, TypeScript and Python SDKs with a CLI, and a remote MCP server that works without a key.
image: https://blockmetric.io/opengraph-image?6299ccd90c1f365a
json_schemas:
- name: EventEnvelope
  property_count: 5
  slug: blockmetric-io-event-envelope
- name: SecurityIncidentsResponse
  property_count: 2
  slug: blockmetric-io-security-incidents-response
- name: SecurityWalletsResponse
  property_count: 2
  slug: blockmetric-io-security-wallets-response
- name: StatusResponse
  property_count: 2
  slug: blockmetric-io-status-response
- name: WalletResponse
  property_count: 2
  slug: blockmetric-io-wallet-response
- name: WhaleFeedResponse
  property_count: 2
  slug: blockmetric-io-whale-feed-response
jsonld:
- class_count: 120
  name: Blockmetric Io Context
  property_count: 486
  slug: blockmetric-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.blockmetric.io; 54 tools listed.
  name: Blockmetric MCP server
  slug: blockmetric-mcp
modified: '2026-12-24'
name: Blockmetric
nav: Providers
network: true
overview: 'Blockmetric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Liquidations API, Markets API, Meta API, and 5 more. Tagged areas include Company, Cryptocurrency, Derivatives, Market Data, and Liquidations.


  The Blockmetric catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Blockmetric''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, support, and 41 more developer resources.'
plans:
- name: Blockmetric Plans Pricing
  plan_count: 6
  slug: blockmetric-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 11
  name: Blockmetric Rate Limits
  slug: blockmetric-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Blockmetric API Rules
  rule_count: 73
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 16
  slug: blockmetric-io-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.52
      facet: regulatory
      mean: 20.6
      score: 50.7
      weight: 0.15
    base: 66.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.91
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 84.5
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 81.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Blockmetric Authentication
  slug: blockmetric-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Blockmetric Domain Security
  slug: blockmetric-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blockmetric Vulnerability Disclosure
  slug: blockmetric-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: blockmetric-funding-and-open-interest
  slug: blockmetric-io-funding-and-open-interest
  url: https://artifacts.apis.io/blockmetric-io/skills/blockmetric-io-funding-and-open-interest.md
- name: blockmetric-liquidation-levels
  slug: blockmetric-io-liquidation-levels
  url: https://artifacts.apis.io/blockmetric-io/skills/blockmetric-io-liquidation-levels.md
- name: blockmetric-liquidations-report
  slug: blockmetric-io-liquidations-report
  url: https://artifacts.apis.io/blockmetric-io/skills/blockmetric-io-liquidations-report.md
slug: blockmetric-io
tags:
- Company
- Cryptocurrency
- Derivatives
- Market Data
- Liquidations
- Blockchain
- Trading
- MCP
website: https://blockmetric.io/
---
