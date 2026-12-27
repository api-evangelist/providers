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
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Betfair Agentic Access
  operation_count: 27
  slug: betfair-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: tcp+ssl://stream-api.betfair.com:443
  baseurl_source: declared
  description: Low-latency, subscription-based push of market and order changes over a persistent raw SSL/TCP socket to stream-api.betfair.com:443. The protocol is CRLF-delimited JSON (one JSON message per line) - N
  name: Betfair Exchange Stream API
  slug: betfair-exchange-stream-api
- description: The Web Vendor Facility for licensed software vendors building web-based betting applications. Uses an OAuth2-style authorization flow so a vendor's web application can obtain access and refresh token
  name: Betfair Vendor API
  slug: betfair-vendor-api
- baseURL: https://api.betfair.com/exchange/betting
  baseurl_source: declared
  description: AccountAPING - account funds, details, statement, and app keys.
  name: Betfair Accounts API
  slug: betfair-accounts-api
- baseURL: https://api.betfair.com/exchange/betting
  baseurl_source: declared
  description: SportsAPING - market navigation, prices, and bet placement.
  name: Betfair Betting API
  slug: betfair-betting-api
- baseURL: https://api.betfair.com/exchange/betting
  baseurl_source: declared
  description: HeartbeatAPING - dead man's switch that cancels unmatched bets.
  name: Betfair Heartbeat API
  slug: betfair-heartbeat-api
- baseURL: https://api.betfair.com/exchange/betting
  baseurl_source: declared
  description: Download purchased historical exchange market data.
  name: Betfair Historic Data API
  slug: betfair-historic-data-api
- baseURL: https://api.betfair.com/exchange/betting
  baseurl_source: declared
  description: Session login, keep-alive, and logout via Betfair identity SSO.
  name: Betfair Identity API
  slug: betfair-identity-api
artifact_total: 38
asyncapis:
- description: 'AsyncAPI 2.6 description of the Betfair **Exchange Stream API** - Betfair''s low-latency, subscription-based push channel for market and order changes. IMPORTANT TRANSPORT NOTE: this is **NOT a WebSock'
  name: Betfair Exchange Stream API (SSL/TCP)
  slug: betfair-asyncapi
collections:
- collection_type: open
  name: Betfair Exchange API (API-NG) Accounts API
  slug: open-betfair-accounts-api
- collection_type: open
  name: Betfair Exchange API (API-NG) Accounts Betting API
  slug: open-betfair-betting-api
- collection_type: open
  name: Betfair Exchange API (API-NG) Accounts Heartbeat API
  slug: open-betfair-heartbeat-api
- collection_type: open
  name: Betfair Exchange API (API-NG) Accounts Historic Data API
  slug: open-betfair-historic-data-api
- collection_type: open
  name: Betfair Exchange API (API-NG) Accounts Identity API
  slug: open-betfair-identity-api
- collection_type: open
  name: Betfair Exchange API (API-NG)
  slug: open-betfair
common:
- group: design
  href: https://artifacts.apis.io/betfair/rules/betfair-rules.yml
  title: ''
  type: Spectral
  url: rules/betfair-rules.yml
- group: design
  href: https://artifacts.apis.io/betfair/rules/betfair-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/betfair-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/betfair/json-ld/betfair-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/betfair-context.jsonld
- group: design
  href: https://artifacts.apis.io/betfair/vocabulary/betfair-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/betfair-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/betfair/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/betfair/data-model/betfair-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betfair-data-model.yml
- group: design
  href: https://artifacts.apis.io/betfair/errors/betfair-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/betfair-problem-types.yml
- group: design
  href: https://artifacts.apis.io/betfair/conformance/betfair-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betfair-conformance.yml
- group: other
  href: https://artifacts.apis.io/betfair/hosts/betfair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betfair-hosts.yml
- group: build
  href: https://artifacts.apis.io/betfair/integrations/betfair-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/betfair-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/betfair/vendors/betfair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betfair-vendors.yml
- group: build
  href: https://artifacts.apis.io/betfair/packages/betfair-packages.yml
  title: ''
  type: SDKs
  url: packages/betfair-packages.yml
- group: build
  href: https://artifacts.apis.io/betfair/packages/betfair-packages.yml
  title: ''
  type: Packages
  url: packages/betfair-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betfair
- group: agent
  href: https://artifacts.apis.io/betfair/agentic-access/betfair-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betfair-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/betfair/security/betfair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betfair-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/betfair/authentication/betfair-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betfair-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betfair
- group: company
  title: ''
  type: Website
  url: https://www.betfair.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.betfair.com/
- group: commercial
  href: https://artifacts.apis.io/betfair/plans/betfair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betfair-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betfair/rate-limits/betfair-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betfair-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betfair/finops/betfair-finops.yml
  title: ''
  type: FinOps
  url: finops/betfair-finops.yml
created: '2026-07-03'
description: Betfair operates the world's largest online betting exchange, where customers back and lay outcomes against each other rather than against a bookmaker. The Betfair Exchange API (API-NG) gives automated clients programmatic access to the exchange - navigating markets, retrieving live prices, placing and managing bets, and reading account state. It is exposed as lightweight JSON-RPC and REST operations over HTTPS under https://api.betfair.com/exchange (the Betting, Accounts, and Heartbeat APIs), with a separate real-time Exchange Stream API delivered over a raw SSL/TCP socket (CRLF-delimited JSON, not WebSocket) for low-latency market and order updates. A Historic Data API and a licensed Vendor (affiliate) API round out the platform. Auth combines an Application Key with a session token (ssoid) obtained from Betfair's identity SSO login.
finops:
- has_sources: true
  method: generated
  name: Betfair Finops
  primary_unit: ''
  service_category: Betting Exchange and Market Data
  slug: betfair-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betfair.png
json_schemas:
- name: AccountFundsResponse
  property_count: 7
  slug: betfair-account-funds-response
- name: CurrentOrderSummaryReport
  property_count: 2
  slug: betfair-current-order-summary-report
- name: HistoricDataFilter
  property_count: 11
  slug: betfair-historic-data-filter
- name: LoginResponse
  property_count: 4
  slug: betfair-login-response
- name: MarketBook
  property_count: 6
  slug: betfair-market-book
- name: MarketCatalogue
  property_count: 4
  slug: betfair-market-catalogue
- name: MarketFilter
  property_count: 10
  slug: betfair-market-filter
- name: PlaceExecutionReport
  property_count: 5
  slug: betfair-place-execution-report
- name: PlaceInstruction
  property_count: 5
  slug: betfair-place-instruction
- name: SsoStatusResponse
  property_count: 4
  slug: betfair-sso-status-response
- name: TimeRange
  property_count: 2
  slug: betfair-time-range
jsonld:
- class_count: 16
  name: Betfair Context
  property_count: 62
  slug: betfair-context
layout: provider
modified: '2026-07-03'
name: Betfair
nav: Providers
network: true
overview: 'Betfair publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Exchange Stream API, Accounts API, Betting API, and 4 more. Tagged areas include Betting Exchange, Sports Betting, Wagering, Trading, and Market Data.


  The Betfair catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Betfair''s developer surface includes authentication, documentation, and 21 more developer resources.'
plans:
- name: Betfair Plans Pricing
  plan_count: 4
  slug: betfair-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: Betfair Rate Limits
  slug: betfair-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Betfair — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 6
  slug: betfair-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Betfair API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 3
  slug: betfair-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 37.8
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betfair/betfair-2026-08-17T122904.png
security:
- kind: authentication
  name: Betfair Authentication
  slug: betfair-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Betfair Domain Security
  slug: betfair-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: betfair-authenticate-session
  slug: betfair-authenticate-session
  url: https://artifacts.apis.io/betfair/skills/betfair-authenticate-session.md
- name: betfair-get-account-overview
  slug: betfair-get-account-overview
  url: https://artifacts.apis.io/betfair/skills/betfair-get-account-overview.md
- name: betfair-historic-data-download
  slug: betfair-historic-data-download
  url: https://artifacts.apis.io/betfair/skills/betfair-historic-data-download.md
- name: betfair-place-bet
  slug: betfair-place-bet
  url: https://artifacts.apis.io/betfair/skills/betfair-place-bet.md
slug: betfair
tags:
- Betting Exchange
- Sports Betting
- Wagering
- Trading
- Market Data
- JSON-RPC
- Streaming
- Sports
website: https://www.betfair.com
---
