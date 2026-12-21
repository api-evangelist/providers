---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Delta Exchange Agentic Access
  operation_count: 53
  slug: delta-exchange-agentic-access
  summary_line: 53 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Official Delta Exchange MCP server (Python, published on PyPI as delta-exchange-mcp and run locally with uvx) exposing market data, account and trading tools over the Delta Exchange India API; market '
  name: Delta Exchange MCP Server
  slug: delta-exchange-mcp
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Get Asset List
  name: Delta Exchange Assets API
  slug: delta-exchange-assets-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: The Heartbeat Management API from Delta Exchange — 2 operation(s) for heartbeat management.
  name: Delta Exchange Heartbeat Management API
  slug: delta-exchange-heartbeat-management-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: L2Orderbook
  name: Delta Exchange Orderbook API
  slug: delta-exchange-orderbook-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: Placing Orders, Cancelling Orders, Placing batch orders, Cancelling batch orders, Get Open orders, Change Orders Leverage. Rate limits have been introduced recently that allows only set number of oper
  name: Delta Exchange Orders API
  slug: delta-exchange-orders-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: Get Open positions, Change Position Margin, Close Position, Close All Position
  name: Delta Exchange Positions API
  slug: delta-exchange-positions-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: Get Product List
  name: Delta Exchange Products API
  slug: delta-exchange-products-api
- baseURL: https://api.india.delta.exchange/v2
  baseurl_source: declared
  description: Get balances, Get transaction history
  name: Delta Exchange Wallet API
  slug: delta-exchange-wallet-api
- baseURL: https://api.india.delta.exchange/
  baseurl_source: declared
  description: The OHLC Candles API from Delta Exchange — 1 operation(s) for ohlc candles.
  name: Delta Exchange OHLC Candles API
  slug: delta-exchange-ohlc-candles-api
- baseURL: https://api.india.delta.exchange/
  baseurl_source: declared
  description: Get Orders History, Get Fill History
  name: Delta Exchange Trade History API
  slug: delta-exchange-trade-history-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/delta-exchange/capabilities/delta-exchange-capability-edges.yml
  title: Delta Exchange Business Capability Map
  type: CapabilityMap
  url: capabilities/delta-exchange-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/delta-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/delta-exchange/well-known/delta-exchange-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delta-exchange-status-security.txt
- group: agent
  href: https://artifacts.apis.io/delta-exchange/agentic-access/delta-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delta-exchange-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/delta-exchange/rate-limits/delta-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delta-exchange-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/rules/delta-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/delta-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/vocabulary/delta-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/delta-exchange-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/data-model/delta-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delta-exchange-data-model.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/conventions/delta-exchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delta-exchange-conventions.yml
- group: start
  href: https://artifacts.apis.io/delta-exchange/sandbox/delta-exchange-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/delta-exchange-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/delta-exchange/security/delta-exchange-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/delta-exchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/delta-exchange/security/delta-exchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/delta-exchange-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/delta-exchange/lifecycle/delta-exchange-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/delta-exchange-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.delta.exchange/
- group: design
  href: https://artifacts.apis.io/delta-exchange/lifecycle/delta-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delta-exchange-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/errors/delta-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delta-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delta-exchange/conformance/delta-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delta-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/delta-exchange/llms/delta-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delta-exchange-llms.txt
- group: build
  href: https://artifacts.apis.io/delta-exchange/mcp/delta-exchange-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/delta-exchange-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/delta-exchange/mcp/delta-exchange-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delta-exchange-mcp.yml
- group: agent
  href: https://artifacts.apis.io/delta-exchange/well-known/delta-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delta-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/delta-exchange/hosts/delta-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delta-exchange-hosts.yml
- group: build
  href: https://artifacts.apis.io/delta-exchange/integrations/delta-exchange-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/delta-exchange-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/delta-exchange/vendors/delta-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delta-exchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/delta-exchange/packages/delta-exchange-packages.yml
  title: ''
  type: SDKs
  url: packages/delta-exchange-packages.yml
- group: build
  href: https://artifacts.apis.io/delta-exchange/packages/delta-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/delta-exchange-packages.yml
- group: auth
  href: https://artifacts.apis.io/delta-exchange/authentication/delta-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delta-exchange-authentication.yml
- group: auth
  href: https://artifacts.apis.io/delta-exchange/security/delta-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delta-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.delta.exchange
- group: docs
  title: ''
  type: Documentation
  url: https://docs.delta.exchange/
- group: company
  title: ''
  type: Blog
  url: https://www.delta.exchange/blog
- group: start
  title: ''
  type: Login
  url: https://www.delta.exchange/app/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.delta.exchange/press
- group: operate
  title: ''
  type: Support
  url: https://www.delta.exchange/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delta.exchange/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delta.exchange/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/delta-exchange
- group: commercial
  title: ''
  type: Pricing
  url: https://www.delta.exchange/fees
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.delta.exchange/algo/delta-exchange-apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delta-exchange/
- group: other
  title: ''
  type: X
  url: https://x.com/Delta_Exchange
- group: commercial
  href: https://artifacts.apis.io/delta-exchange/terms/delta-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delta-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delta-exchange/privacy/delta-exchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delta-exchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delta-exchange/eligibility/delta-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delta-exchange-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/delta-exchange/data-license/delta-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delta-exchange-data-license.yml
created: '2026-10-13'
description: Delta Exchange is a derivatives-focused crypto exchange; Delta Exchange India (operated by Excelium Technologies Private Limited, FIU-registered) offers INR-settled perpetual futures, BTC and ETH call and put options and spot markets. It publishes a Swagger 2.0 REST API v2 (api.india.delta.exchange), WebSocket market and account feeds, a demo/testnet environment, official Python and Node REST clients, and an official local MCP server (delta-exchange-mcp on PyPI).
image: https://static.delta.exchange/seo/india/delta_twitter_og_img.jpg
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 41 tools listed.
  name: Delta Exchange MCP Server
  slug: delta-exchange-mcp
modified: '2026-10-13'
name: Delta Exchange
nav: Providers
network: true
overview: 'Delta Exchange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assets API, Heartbeat Management API, Orderbook API, and 7 more. Tagged areas include Company, Cryptocurrency, Crypto Exchanges, Derivatives, and Trading.


  The Delta Exchange catalog on APIs.io includes 1 Spectral governance ruleset.


  Delta Exchange''s developer surface includes sandbox, authentication, documentation, engineering blog, support, pricing, and 39 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 4
  name: Delta Exchange Rate Limits
  slug: delta-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Delta Exchange API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: delta-exchange-rules
score:
  band: strong
  composite: 54.5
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
    base: 52.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.48
  coverage:
    artifact_dirs: 33
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 53.0
    developer_ergonomics: 52.9
    discoverability: 83.3
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/delta-exchange/delta-exchange-2026-11-03T130512.png
security:
- kind: authentication
  name: Delta Exchange Authentication
  slug: delta-exchange-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Delta Exchange Domain Security
  slug: delta-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Delta Exchange Vulnerability Disclosure
  slug: delta-exchange-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: delta-exchange-place-and-manage-order
  slug: delta-exchange-place-and-manage-order
- name: delta-exchange-portfolio-check
  slug: delta-exchange-portfolio-check
slug: delta-exchange
tags:
- Company
- Cryptocurrency
- Crypto Exchanges
- Derivatives
- Trading
- Options
- Futures
- Market Data
website: https://www.delta.exchange
---
