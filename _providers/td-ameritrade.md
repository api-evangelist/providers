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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: TD Ameritrade Agentic Access
  operation_count: 36
  slug: td-ameritrade-agentic-access
  summary_line: 36 operations · 12 acting
api_count: 1
apis:
- description: Provides REST endpoints for accessing real-time and historical market data. Includes current quotes for single and multiple symbols, historical price history for equities and ETFs, options chains with
  name: TD Ameritrade Market Data API
  slug: td-ameritrade-market-data-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: Provides REST endpoints for searching and retrieving instrument details by symbol or CUSIP. Supports searching by symbol or description and retrieving fundamental data including financial ratios, earn
  name: TD Ameritrade Instruments API
  slug: td-ameritrade-instruments-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: Implements OAuth 2.0 token-based authentication as described in RFC6749 section 1.3.1. Applications registered on the TD Ameritrade Developer Portal receive a Consumer Key (client_id). Access tokens a
  name: TD Ameritrade Authentication API
  slug: td-ameritrade-authentication-api
- description: Provides a WebSocket-based streaming API that delivers up-to-the-second market data including real-time Level 1 and Level 2 quotes, time and sales data for equities, options, and futures, as well as o
  name: TD Ameritrade Streaming Market Data API
  slug: td-ameritrade-streaming-market-data-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Accounts and Trading API from TD Ameritrade — 7 operation(s) for accounts and trading.
  name: TD Ameritrade Accounts and Trading API
  slug: td-ameritrade-accounts-and-trading-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Authentication API from TD Ameritrade — 1 operation(s) for authentication.
  name: TD Ameritrade Authentication API
  slug: td-ameritrade-authentication-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Instruments API from TD Ameritrade — 2 operation(s) for instruments.
  name: TD Ameritrade Instruments API
  slug: td-ameritrade-instruments-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Market Hours API from TD Ameritrade — 2 operation(s) for market hours.
  name: TD Ameritrade Market Hours API
  slug: td-ameritrade-market-hours-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Movers API from TD Ameritrade — 1 operation(s) for movers.
  name: TD Ameritrade Movers API
  slug: td-ameritrade-movers-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Option Chains API from TD Ameritrade — 1 operation(s) for option chains.
  name: TD Ameritrade Option Chains API
  slug: td-ameritrade-option-chains-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Price History API from TD Ameritrade — 1 operation(s) for price history.
  name: TD Ameritrade Price History API
  slug: td-ameritrade-price-history-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Quotes API from TD Ameritrade — 2 operation(s) for quotes.
  name: TD Ameritrade Quotes API
  slug: td-ameritrade-quotes-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Transaction History API from TD Ameritrade — 2 operation(s) for transaction history.
  name: TD Ameritrade Transaction History API
  slug: td-ameritrade-transaction-history-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The User Info & Preferences API from TD Ameritrade — 3 operation(s) for user info & preferences.
  name: TD Ameritrade User Info & Preferences API
  slug: td-ameritrade-user-info-preferences-api
- baseURL: https://api.tdameritrade.com/v1
  baseurl_source: declared
  description: The Watchlist API from TD Ameritrade — 3 operation(s) for watchlist.
  name: TD Ameritrade Watchlist API
  slug: td-ameritrade-watchlist-api
artifact_total: 36
collections:
- collection_type: open
  name: TD Ameritrade Accounts and Trading API
  slug: open-td-ameritrade-accounts-and-trading-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Authentication API
  slug: open-td-ameritrade-authentication-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Instruments API
  slug: open-td-ameritrade-instruments-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Market Hours API
  slug: open-td-ameritrade-market-hours-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Movers API
  slug: open-td-ameritrade-movers-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Option Chains API
  slug: open-td-ameritrade-option-chains-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Price History API
  slug: open-td-ameritrade-price-history-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Quotes API
  slug: open-td-ameritrade-quotes-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Transaction History API
  slug: open-td-ameritrade-transaction-history-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading User Info & Preferences API
  slug: open-td-ameritrade-user-info-preferences-api
- collection_type: open
  name: TD Ameritrade Accounts and Trading Watchlist API
  slug: open-td-ameritrade-watchlist-api
common:
- group: other
  href: https://artifacts.apis.io/td-ameritrade/capabilities/td-ameritrade-capability-edges.yml
  title: TD Ameritrade Business Capability Map
  type: CapabilityMap
  url: capabilities/td-ameritrade-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://tdameritrade.com
- group: agent
  href: https://artifacts.apis.io/td-ameritrade/agentic-access/td-ameritrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/td-ameritrade-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/td-ameritrade/security/td-ameritrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/td-ameritrade-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/td-ameritrade/authentication/td-ameritrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/td-ameritrade-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tdameritrade.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tdameritrade.com/content/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tdameritrade.com/apis
- group: auth
  title: ''
  type: Authentication
  url: https://developer.tdameritrade.com/authentication/apis
- group: auth
  title: ''
  type: AuthenticationFAQ
  url: https://developer.tdameritrade.com/content/authentication-faq
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/td-ameritrade/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/td-ameritrade/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/td-ameritrade/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.tdameritrade.com/content/td-ameritrade-api-terms-use
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.tdameritrade.com/content/getting-started
- group: operate
  title: ''
  type: DeprecationNotice
  url: https://blog.pickmytrade.trade/td-ameritrade-have-api-2025/
- group: docs
  title: ''
  type: MigrationGuide
  url: https://developer.schwab.com/
created: '2024-01-01'
description: TD Ameritrade was a US retail brokerage that provided REST APIs for trading equities and options, accessing streaming market data, managing brokerage accounts, and retrieving historical and real-time market data. Following the Charles Schwab acquisition, the TD Ameritrade API was shut down on May 10, 2024. Schwab has ported much of the original functionality into the Schwab Trader API.
examples:
- key_count: 1
  name: TD Ameritrade Examples
  slug: td-ameritrade-examples
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/td-ameritrade.png
json_schemas:
- name: TD Ameritrade API Schemas
  property_count: 0
  slug: td-ameritrade
jsonld:
- class_count: 0
  name: Td Ameritrade Context
  property_count: 0
  slug: td-ameritrade
layout: provider
modified: '2026-09-16'
name: TD Ameritrade
nav: Providers
network: true
overview: 'TD Ameritrade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Instruments API, Authentication API, Accounts and Trading API, and 12 more. Tagged areas include Brokerage, Trading, Finance, Stocks, and Options.


  The TD Ameritrade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TD Ameritrade''s developer surface includes authentication, developer portal, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 35
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: TD Ameritrade — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: td-ameritrade-jsonschema-spectral-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TD Ameritrade Authentication
  slug: td-ameritrade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TD Ameritrade Domain Security
  slug: td-ameritrade-domain-security
  summary_line: DMARC
slug: td-ameritrade
tags:
- Brokerage
- Trading
- Finance
- Stocks
- Options
- Market Data
- Streaming
- Defunct
website: https://tdameritrade.com
---
