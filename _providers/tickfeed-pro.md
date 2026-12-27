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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: tickfeed-pro Agentic Access
  operation_count: 22
  slug: tickfeed-pro-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: The account API from tickfeed-pro — 2 operation(s) for account.
  name: tickfeed-pro Account API
  phrasing_intents:
  - id: public_pricing_pricing_get
    intent: Get usage prices
    question: How much does each unit of usage cost?
  - id: usage_v1_usage_get
    intent: Check usage balance and spend
    question: How much have I spent on usage this month?
  phrasing_ops: 2
  slug: tickfeed-pro-account-api
- description: The market data API from tickfeed-pro — 6 operation(s) for market data.
  name: tickfeed-pro market data API
  phrasing_intents:
  - id: list_symbols_v1_symbols_get
    intent: List supported symbols and trading sessions
    question: Which currency pairs and commodities can I trade with TickFeed?
  - id: get_price_v1_price__symbol__get
    intent: Get the latest bid and ask for a symbol
    question: What is the current bid and ask for EURUSD?
  - id: get_prices_v1_prices_get
    intent: Get latest prices for several symbols at once
    question: Can I get the latest bid and ask for many currency pairs in one request?
  - id: get_candles_v1_candles__symbol__get
    intent: Get OHLC candles for a symbol
    question: Can I pull hourly candles for GBPUSD?
  - id: get_ticks_v1_ticks__symbol__get
    intent: Get raw tick history for a symbol
    question: Can I see every bid and ask change for a currency pair?
  - id: get_gaps_v1_candles__symbol__gaps_get
    intent: Find missing intervals in candle history
    question: Where is the gap in the stored candle history for a symbol?
  phrasing_ops: 6
  slug: tickfeed-pro-market-data-api
- description: The system API from tickfeed-pro — 3 operation(s) for system.
  name: tickfeed-pro System API
  phrasing_intents:
  - id: health_health_get
    intent: Check service health
    question: Is the Tickfeed service up right now?
  - id: status_status_get
    intent: Get public service status
    question: What is the overall service status and per-symbol freshness?
  - id: status_json_status_json_get
    intent: Get status as JSON
    question: Can I get the status as JSON instead of the status page?
  phrasing_ops: 3
  slug: tickfeed-pro-system-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/tickfeed-pro/capabilities/tickfeed-pro-capability-edges.yml
  title: tickfeed-pro Business Capability Map
  type: CapabilityMap
  url: capabilities/tickfeed-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickfeed-pro/agentic-access/tickfeed-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickfeed-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tickfeed-pro/plans/tickfeed-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickfeed-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/rules/tickfeed-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/tickfeed-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/json-ld/tickfeed-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickfeed-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/vocabulary/tickfeed-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickfeed-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tickfeed-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/data-model/tickfeed-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickfeed-pro-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tickfeed-pro/changelog/tickfeed-pro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tickfeed-pro-changelog.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/conventions/tickfeed-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickfeed-pro-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tickfeed-pro/authentication/tickfeed-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickfeed-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/lifecycle/tickfeed-pro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tickfeed-pro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/errors/tickfeed-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickfeed-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickfeed-pro/conformance/tickfeed-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickfeed-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickfeed-pro/mcp/tickfeed-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tickfeed-pro-mcp.yml
- group: other
  href: https://artifacts.apis.io/tickfeed-pro/hosts/tickfeed-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickfeed-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickfeed-pro/vendors/tickfeed-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickfeed-pro-vendors.yml
- group: build
  href: https://artifacts.apis.io/tickfeed-pro/packages/tickfeed-pro-packages.yml
  title: ''
  type: SDKs
  url: packages/tickfeed-pro-packages.yml
- group: build
  href: https://artifacts.apis.io/tickfeed-pro/packages/tickfeed-pro-packages.yml
  title: ''
  type: Packages
  url: packages/tickfeed-pro-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://tickfeed.pro/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://tickfeed.pro/changelog
- group: auth
  href: https://artifacts.apis.io/tickfeed-pro/security/tickfeed-pro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickfeed-pro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickfeed-pro/security/tickfeed-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickfeed-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickfeed.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tickfeed.pro/developer-guide
- group: docs
  title: ''
  type: Documentation
  url: https://tickfeed.pro/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tickfeed.pro/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://tickfeed.pro/developer-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://tickfeed.pro/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickfeed.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickfeed.pro/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://tickfeed.pro/status
- group: start
  title: ''
  type: SignUp
  url: https://tickfeed.pro/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TickFeedAPI
- group: commercial
  href: https://artifacts.apis.io/tickfeed-pro/terms/tickfeed-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickfeed-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickfeed-pro/privacy/tickfeed-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickfeed-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tickfeed-pro/eligibility/tickfeed-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tickfeed-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tickfeed-pro/ai-preferences/tickfeed-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tickfeed-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tickfeed-pro/data-license/tickfeed-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tickfeed-pro-data-license.yml
created: '2026-10-31'
description: TickFeed provides real‑time and historical market data for gold, silver and 60 forex pairs via a REST API and an MCP server for AI assistants. Developers can access live bid/ask prices, OHLC candles, market hours, and symbol lists. The service offers a pay‑as‑you‑go pricing model with free credits for new accounts, detailed documentation, and a status page. It is operated by a sole trader in the United Kingdom.
finops:
- has_sources: true
  method: derived
  name: tickfeed-pro Finops
  primary_unit: ''
  service_category: ''
  slug: tickfeed-pro-finops
  template: true
image: https://tickfeed.pro/static/brand/logo-512.png
json_schemas:
- name: CandlesResponse
  property_count: 8
  slug: tickfeed-pro-candles-response
- name: GapsResponse
  property_count: 5
  slug: tickfeed-pro-gaps-response
- name: PriceResponse
  property_count: 12
  slug: tickfeed-pro-price-response
- name: PublicHealthResponse
  property_count: 3
  slug: tickfeed-pro-public-health-response
- name: TicksResponse
  property_count: 6
  slug: tickfeed-pro-ticks-response
- name: UsageResponse
  property_count: 13
  slug: tickfeed-pro-usage-response
jsonld:
- class_count: 18
  name: Tickfeed Pro Context
  property_count: 70
  slug: tickfeed-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at tickfeed.pro requiring OAuth.
  name: tickfeed-pro MCP Server
  slug: tickfeed-pro-mcp-yml
modified: '2026-10-31'
name: tickfeed-pro
nav: Providers
network: true
overview: 'tickfeed-pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, market data API, and System API. Tagged areas include Company, Finance, Market Data, Foreign Exchange, and Gold.


  The tickfeed-pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tickfeed-pro''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: tickfeed-pro Plans Pricing
  plan_count: 1
  slug: tickfeed-pro-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: tickfeed-pro Rate Limits
  slug: tickfeed-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: tickfeed-pro API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: tickfeed-pro-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    base: 58.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.4
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.0
    catalog_earned_first_party: 8.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 33.3
    contract_quality: 65.3
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tickfeed-pro/tickfeed-pro-2026-11-03T144743.png
security:
- kind: authentication
  name: tickfeed-pro Authentication
  slug: tickfeed-pro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tickfeed-pro Domain Security
  slug: tickfeed-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tickfeed-pro Vulnerability Disclosure
  slug: tickfeed-pro-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: account
  slug: account
  url: https://artifacts.apis.io/tickfeed-pro/skills/account.md
- name: market-data
  slug: market-data
  url: https://artifacts.apis.io/tickfeed-pro/skills/market-data.md
- name: system
  slug: system
  url: https://artifacts.apis.io/tickfeed-pro/skills/system.md
slug: tickfeed-pro
tags:
- Company
- Finance
- Market Data
- Foreign Exchange
- Gold
- MCP
website: https://tickfeed.pro/
---
