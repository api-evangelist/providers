---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 2
  name: Pipwire Agentic Access
  operation_count: 35
  slug: pipwire-io-agentic-access
  summary_line: 35 operations · 15 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Hosted Streamable HTTP MCP server giving AI agents (Claude, Codex, Cursor, VS Code, Windsurf) read tools for MT5 accounts and, for trade keys with MCP trading turned on, order placement, modification,
  name: Pipwire MT5 MCP Server
  slug: pipwire-mcp-server
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The accounts API from Pipwire, for accounts.
  name: Pipwire Accounts API
  slug: pipwire-io-accounts-api
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The Health API from Pipwire, for health.
  name: Pipwire Health API
  slug: pipwire-io-health-api
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The market API from Pipwire, for market.
  name: Pipwire Market API
  slug: pipwire-io-market-api
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The status API from Pipwire, for status.
  name: Pipwire Status API
  slug: pipwire-io-status-api
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The trading API from Pipwire, for trading.
  name: Pipwire Trading API
  slug: pipwire-io-trading-api
- baseURL: https://api.pipwire.io
  baseurl_source: declared
  description: The usage API from Pipwire, for usage.
  name: Pipwire Usage API
  slug: pipwire-io-usage-api
artifact_total: 23
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pipwire.io\\n\\ncurl
- group: agent
  href: https://artifacts.apis.io/pipwire-io/agentic-access/pipwire-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipwire-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pipwire-io/rate-limits/pipwire-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipwire-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipwire-io/plans/pipwire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipwire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/rules/pipwire-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pipwire-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/json-ld/pipwire-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipwire-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipwire-io/vocabulary/pipwire-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipwire-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipwire-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/data-model/pipwire-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipwire-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/conventions/pipwire-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pipwire-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/conventions/pipwire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipwire-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pipwire-io/authentication/pipwire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipwire-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/lifecycle/pipwire-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipwire-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/errors/pipwire-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipwire-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipwire-io/conformance/pipwire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipwire-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipwire-io/overlays/pipwire-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pipwire-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pipwire-io/llms/pipwire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipwire-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pipwire-io/mcp/pipwire-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pipwire-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pipwire-io/mcp/pipwire-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipwire-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pipwire-io/hosts/pipwire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipwire-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pipwire-io/integrations/pipwire-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pipwire-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pipwire-io/vendors/pipwire-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pipwire-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pipwire.io/status
- group: company
  title: ''
  type: Website
  url: https://pipwire.io/
- group: auth
  href: https://artifacts.apis.io/pipwire-io/security/pipwire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipwire-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pipwire.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.pipwire.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pipwire.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pipwire.io/signup
- group: start
  title: ''
  type: Login
  url: https://pipwire.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipwire.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipwire.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pipwire.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://pipwire.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://pipwire.io/privacy
created: '2026-12-25'
description: Pipwire (Pipwire MT5, operated by HelixAI Systems LLC) is a hosted REST, WebSocket and MCP API for MetaTrader 5 trading accounts. A customer connects a broker login and Pipwire runs and monitors a dedicated MT5 terminal for it, then serves balances, positions, deal and order history, symbols, live prices and candles over HTTPS, places, changes and cancels orders with clientId replay protection, streams position, order, account and price events over WebSocket, and exposes the same surface to AI agents through a hosted MCP server with an ask-before-trade mode, a kill switch and per-key order caps. It also runs an MT5 trade copier. Priced per connected account per month. Not affiliated with MetaQuotes Ltd.
image: https://pipwire.io/landing/og.png
json_schemas:
- name: AccountIn
  property_count: 6
  slug: pipwire-io-account-in
- name: AccountPatch
  property_count: 2
  slug: pipwire-io-account-patch
- name: ModifyIn
  property_count: 2
  slug: pipwire-io-modify-in
- name: OrderIn
  property_count: 13
  slug: pipwire-io-order-in
- name: PendingPatch
  property_count: 5
  slug: pipwire-io-pending-patch
jsonld:
- class_count: 7
  name: Pipwire Io Context
  property_count: 22
  slug: pipwire-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pipwire.io over streamable HTTP requiring an API key; 16 tools listed.
  name: Pipwire MT5 MCP server
  slug: pipwire
modified: '2026-12-25'
name: Pipwire
nav: Providers
network: true
overview: 'Pipwire publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Health API, Market API, and 4 more. Tagged areas include Company, Trading, MetaTrader 5, Foreign Exchange, and Brokerage.


  The Pipwire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pipwire''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Pipwire Plans Pricing
  plan_count: 2
  slug: pipwire-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Pipwire Rate Limits
  slug: pipwire-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Pipwire API Rules
  rule_count: 40
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 5
  slug: pipwire-io-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.2
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipwire Authentication
  slug: pipwire-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pipwire Domain Security
  slug: pipwire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: pipwire-io-kill-switch
  slug: pipwire-io-kill-switch
  url: https://artifacts.apis.io/pipwire-io/skills/pipwire-io-kill-switch.md
- name: pipwire-io-place-order-safely
  slug: pipwire-io-place-order-safely
  url: https://artifacts.apis.io/pipwire-io/skills/pipwire-io-place-order-safely.md
- name: pipwire-io-read-account-and-positions
  slug: pipwire-io-read-account-and-positions
  url: https://artifacts.apis.io/pipwire-io/skills/pipwire-io-read-account-and-positions.md
slug: pipwire-io
tags:
- Company
- Trading
- MetaTrader 5
- Foreign Exchange
- Brokerage
- MCP
- WebSocket
- Fintech
website: https://pipwire.io/
---
