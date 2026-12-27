---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: FxSocket Agentic Access
  operation_count: 31
  slug: fxsocket-com-agentic-access
  summary_line: 31 operations · 19 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Read-only remote Model Context Protocol server giving AI agents access to MetaTrader 4, MetaTrader 5 and cTrader account data, open positions, trade history, quotes, symbol specifications and price hi
  name: FxSocket MCP Server
  slug: fxsocket-com-mcp
- baseURL: https://api.fxsocket.com/v1
  baseurl_source: declared
  description: 'REST API for MetaTrader 4, MetaTrader 5 and cTrader accounts: link and manage accounts, account info and summaries, quotes, symbols and price history, open orders, order send/modify/close with an Idem'
  name: FxSocket Platform API
  slug: fxsocket-com-platform-api
artifact_total: 23
asyncapis:
- description: ''
  name: Fxsocket Com Webhooks
  slug: fxsocket-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fxsocket-com/mcp/fxsocket-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fxsocket-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fxsocket-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/asyncapi/fxsocket-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fxsocket-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fxsocket-com/agentic-access/fxsocket-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fxsocket-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/conventions/fxsocket-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fxsocket-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/conventions/fxsocket-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fxsocket-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/errors/fxsocket-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fxsocket-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/fxsocket-com/mcp/fxsocket-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fxsocket-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fxsocket-com/well-known/fxsocket-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fxsocket-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/fxsocket-com/integrations/fxsocket-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fxsocket-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fxsocket-com/plans/fxsocket-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxsocket-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/rules/fxsocket-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fxsocket-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/json-ld/fxsocket-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fxsocket-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fxsocket-com/vocabulary/fxsocket-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fxsocket-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/data-model/fxsocket-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fxsocket-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fxsocket-com/authentication/fxsocket-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxsocket-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fxsocket-com/conformance/fxsocket-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxsocket-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxsocket-com/llms/fxsocket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxsocket-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fxsocket-com/hosts/fxsocket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fxsocket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fxsocket-com/vendors/fxsocket-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fxsocket-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fxsocket-com/packages/fxsocket-com-packages.yml
  title: ''
  type: Packages
  url: packages/fxsocket-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fxsocket.com
- group: build
  title: ''
  type: SDKs
  url: https://fxsocket.com/sdks
- group: start
  title: ''
  type: Login
  url: https://app.fxsocket.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://fxsocket.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/fxsocket-com/security/fxsocket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxsocket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fxsocket.com
- group: docs
  title: ''
  type: Documentation
  url: https://fxsocket.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fxsocket.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fxsocket.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://fxsocket.com/blog/rss.xml
- group: docs
  title: ''
  type: APIReference
  url: https://fxsocket.com/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fxsocket-com
- group: operate
  title: ''
  type: Support
  url: https://fxsocket.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fxsocket.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fxsocket.com/privacy
- group: commercial
  href: https://artifacts.apis.io/fxsocket-com/terms/fxsocket-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fxsocket-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fxsocket-com/privacy/fxsocket-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fxsocket-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fxsocket-com/eligibility/fxsocket-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fxsocket-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fxsocket-com/ai-preferences/fxsocket-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fxsocket-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fxsocket-com/data-license/fxsocket-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fxsocket-com-data-license.yml
created: '2026-10-29'
description: FxSocket provides cloud-hosted REST and WebSocket APIs for MetaTrader 4, MetaTrader 5 and cTrader, so developers can trade forex, CFDs and other assets programmatically without managing local terminals or a VPS. MetaTrader accounts run on a dedicated MT4 or MT5 terminal in FxSocket's cloud and cTrader accounts connect through FxSocket's cTrader bridge on Spotware's Open API. The platform offers trade execution, account management and market data over HTTP and real-time sockets, official Python and Node.js SDKs, and a read-only remote MCP server. It targets prop firms, algo traders and developers seeking automated trading infrastructure.
image: https://fxsocket.com/opengraph-image?ebabf6aae38a5262
json_schemas:
- name: GetV1SubscriptionResponse
  property_count: 10
  slug: fxsocket-com-get-v1-subscription-response
- name: GetV1WalletTopupIdResponse
  property_count: 10
  slug: fxsocket-com-get-v1-wallet-topup-id-response
- name: PostV1OrdersCloseRequest
  property_count: 10
  slug: fxsocket-com-post-v1-orders-close-request
- name: PostV1OrdersRequest
  property_count: 14
  slug: fxsocket-com-post-v1-orders-request
- name: PostV1WalletTopupRequest
  property_count: 4
  slug: fxsocket-com-post-v1-wallet-topup-request
- name: PostV1WalletTopupResponse
  property_count: 10
  slug: fxsocket-com-post-v1-wallet-topup-response
- name: V1Account
  property_count: 16
  slug: fxsocket-com-v1-account
- name: V1CreateAccount
  property_count: 10
  slug: fxsocket-com-v1-create-account
- name: V1CtraderSignIn
  property_count: 6
  slug: fxsocket-com-v1-ctrader-sign-in
- name: V1PrivateServer
  property_count: 10
  slug: fxsocket-com-v1-private-server
- name: V1Subscription
  property_count: 10
  slug: fxsocket-com-v1-subscription
- name: V1TopUp
  property_count: 10
  slug: fxsocket-com-v1-top-up
jsonld:
- class_count: 10
  name: Fxsocket Com Context
  property_count: 39
  slug: fxsocket-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fxsocket.com requiring an API key.
  name: FxSocket MCP Server
  slug: fxsocket-com-mcp-yml
modified: '2026-12-05'
name: FxSocket
nav: Providers
network: true
overview: 'FxSocket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Platform API, and 1 more. Tagged areas include Company, Fintech, Trading, Cloud, and Meta Trader.


  The FxSocket catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FxSocket''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, API reference, support, and 34 more developer resources.'
plans:
- name: FxSocket Plans Pricing
  plan_count: 3
  slug: fxsocket-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: FxSocket API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 6
  slug: fxsocket-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.97
  coverage:
    artifact_dirs: 34
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 38.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fxsocket-com/fxsocket-com-2026-11-03T132425.png
security:
- kind: authentication
  name: FxSocket Authentication
  slug: fxsocket-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FxSocket Domain Security
  slug: fxsocket-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-accounts
  slug: fxsocket-com-list-accounts
  url: https://artifacts.apis.io/fxsocket-com/skills/fxsocket-com-list-accounts.md
slug: fxsocket-com
tags:
- Company
- Fintech
- Trading
- Cloud
- Meta Trader
- C Trader
- MCP
website: https://fxsocket.com
---
