---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PolyTest Agentic Access
  operation_count: 7
  slug: polytest-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that lets AI assistants list markets, read snapshots and order books, sample price series and check plan limits; anonymous clients can list tools
  name: PolyTest MCP Server
  slug: polytest-mcp-server
- baseURL: https://api.polytest.io/api/v1
  baseurl_source: declared
  description: Plan limits for the API key in use.
  name: PolyTest Account API
  slug: polytest-io-account-api
- baseURL: https://api.polytest.io/api/v1
  baseurl_source: declared
  description: Service health check endpoint.
  name: PolyTest Health API
  slug: polytest-io-health-api
- baseURL: https://api.polytest.io/api/v1
  baseurl_source: declared
  description: Query Polymarket crypto Up/Down prediction markets. Filter by market type (5m, 15m, 1hr, 4hr, 24hr) and coin (btc, eth, sol). 4hr and 24hr markets exist for btc only.
  name: PolyTest Markets API
  slug: polytest-io-markets-api
- baseURL: https://api.polytest.io/api/v1
  baseurl_source: declared
  description: Historical price snapshots with optional full orderbook depth (up to 15 levels bid/ask). Sub-second resolution for precise backtesting.
  name: PolyTest Snapshots API
  slug: polytest-io-snapshots-api
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/polytest-io/integrations/polytest-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polytest-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/polytest-io/agentic-access/polytest-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polytest-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/polytest-io/rate-limits/polytest-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polytest-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polytest-io/plans/polytest-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polytest-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/rules/polytest-io-rules.yml
  title: ''
  type: Spectral
  url: rules/polytest-io-rules.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/json-ld/polytest-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polytest-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/polytest-io/vocabulary/polytest-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polytest-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polytest-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/data-model/polytest-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polytest-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/conventions/polytest-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polytest-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/polytest-io/security/polytest-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/polytest-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/lifecycle/polytest-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polytest-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/errors/polytest-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polytest-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polytest-io/conformance/polytest-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polytest-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polytest-io/llms/polytest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polytest-io-llms.txt
- group: build
  href: https://artifacts.apis.io/polytest-io/mcp/polytest-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/polytest-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/polytest-io/mcp/polytest-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polytest-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/polytest-io/well-known/polytest-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polytest-io-security.txt
- group: auth
  href: https://artifacts.apis.io/polytest-io/well-known/polytest-io-polytest-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polytest-io-polytest-security.txt
- group: agent
  href: https://artifacts.apis.io/polytest-io/well-known/polytest-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polytest-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/polytest-io/hosts/polytest-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polytest-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/polytest-io/vendors/polytest-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polytest-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/polytest-io/packages/polytest-io-packages.yml
  title: ''
  type: Packages
  url: packages/polytest-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@polytest/sdk
- group: auth
  href: https://artifacts.apis.io/polytest-io/authentication/polytest-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polytest-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://polytest.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.polytest.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.polytest.io/docs/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://www.polytest.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.polytest.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polytest.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.polytest.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.polytest.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polytest.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polytest.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.polytest.io/contact
- group: operate
  title: ''
  type: Roadmap
  url: https://www.polytest.io/docs/roadmap
- group: operate
  title: ''
  type: FAQ
  url: https://www.polytest.io/docs/faq
- group: auth
  href: https://artifacts.apis.io/polytest-io/security/polytest-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polytest-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polytest-io/security/polytest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polytest-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.polytest.io/privacy
created: '2026-12-25'
description: PolyTest is a Polymarket backtesting data service that serves historical snapshots of Polymarket's crypto Up/Down prediction markets (BTC, ETH and SOL across 5m, 15m and 1hr windows, plus 4hr and 24hr for BTC) with full order book depth and sub-second timestamps, so traders and researchers can replay markets and test strategies without look-ahead bias. It is delivered as a REST API keyed by an X-API-Key header, an official TypeScript SDK (@polytest/sdk), and a hosted MCP server listed in the Claude and ChatGPT plugin directories.
image: https://www.polytest.io/icon.svg
json_schemas:
- name: Limits
  property_count: 6
  slug: polytest-io-limits
- name: Market
  property_count: 18
  slug: polytest-io-market
- name: Snapshot
  property_count: 8
  slug: polytest-io-snapshot
jsonld:
- class_count: 6
  name: Polytest Io Context
  property_count: 41
  slug: polytest-io-context
layout: provider
mcp_servers:
- description: PolyTest operates a hosted remote MCP server at https://mcp.polytest.io/mcp (Streamable HTTP) and ships a local stdio alternative, npx -y @polytest/mcp. Anonymous initialize and tools/list answered 20
  name: PolyTest MCP Server
  slug: polytest
modified: '2026-12-25'
name: PolyTest
nav: Providers
network: true
overview: 'PolyTest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Health API, Markets API, and 2 more. Tagged areas include Company, Prediction Markets, Polymarket, Backtesting, and Market Data.


  The PolyTest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PolyTest''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: PolyTest Plans Pricing
  plan_count: 4
  slug: polytest-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: PolyTest Rate Limits
  slug: polytest-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: PolyTest API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: polytest-io-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 20.6
      score: 38.1
      weight: 0.15
    base: 58.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PolyTest Authentication
  slug: polytest-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PolyTest Domain Security
  slug: polytest-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: PolyTest Vulnerability Disclosure
  slug: polytest-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: polytest-backtest-market-snapshots
  slug: polytest-io-backtest-market-snapshots
  url: https://artifacts.apis.io/polytest-io/skills/polytest-io-backtest-market-snapshots.md
- name: polytest-snapshot-at-timestamp
  slug: polytest-io-snapshot-at-timestamp
  url: https://artifacts.apis.io/polytest-io/skills/polytest-io-snapshot-at-timestamp.md
slug: polytest-io
tags:
- Company
- Prediction Markets
- Polymarket
- Backtesting
- Market Data
- Trading
- Cryptocurrency
- Historical Data
- MCP
website: https://polytest.io/
---
